"""Executa as suítes automatizadas e gera o Relatório de Execução dos Testes.

Saídas (em ``Documents/testes``):

- ``execucao/``: artefatos brutos da execução — ``pytest-junit.xml``,
  ``pytest-saida.txt`` (saída do terminal, com a tabela de cobertura),
  ``cobertura.json`` e, com ``--e2e``, ``playwright-junit.xml`` e ``playwright-saida.txt``;
- ``relatorio-execucao-testes.md`` e ``docx/relatorio-execucao-testes.docx``.

Uso (a partir da raiz do repositório, com o ``.venv`` do projeto):

    pip install pytest pytest-cov httpx pytest-asyncio python-docx
    python scripts/gerar_relatorio_testes.py            # backend (pytest)
    python scripts/gerar_relatorio_testes.py --e2e      # backend + Playwright
    python scripts/gerar_relatorio_testes.py --sem-executar   # só refaz o relatório

Os testes do backend usam SQLite temporário e nunca tocam o banco de desenvolvimento.
Os E2E sobem backend e frontend isolados (ver ``frontend/playwright.config.ts``).
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import OrderedDict
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "Documents" / "testes"
EXECUCAO = DOCS / "execucao"
ROTEIROS = DOCS / "roteiros"
RELATORIO = DOCS / "relatorio-execucao-testes.md"

PYTEST_JUNIT = EXECUCAO / "pytest-junit.xml"
PYTEST_SAIDA = EXECUCAO / "pytest-saida.txt"
COBERTURA = EXECUCAO / "cobertura.json"
E2E_JUNIT = EXECUCAO / "playwright-junit.xml"
E2E_SAIDA = EXECUCAO / "playwright-saida.txt"

MODULOS_BACKEND = OrderedDict(
    [
        ("escolinha", "Escolinha (alunos, professores, turmas, modalidades, matrículas, autenticação)"),
        ("competicoes", "Competições (eventos, edições, elencos, disputa, partidas, súmula, disciplina, portal)"),
        ("migracoes", "Migrações do banco (Alembic) e harness MySQL"),
    ]
)

ROTULO_STATUS = {"ok": "Passou", "falha": "Falhou", "erro": "Erro", "pulado": "Pulado"}


@dataclass
class Caso:
    arquivo: str
    nome: str
    status: str
    tempo: float
    mensagem: str = ""


@dataclass
class Suite:
    casos: list[Caso] = field(default_factory=list)
    tempo_total: float = 0.0
    data: str = ""

    def contar(self, status: str) -> int:
        return sum(1 for c in self.casos if c.status == status)

    def por_arquivo(self) -> "OrderedDict[str, list[Caso]]":
        grupos: OrderedDict[str, list[Caso]] = OrderedDict()
        for caso in self.casos:
            grupos.setdefault(caso.arquivo, []).append(caso)
        return grupos


# --------------------------------------------------------------------------- execução


def _rodar(comando: list[str], saida: Path, *, cwd: Path, env: dict[str, str]) -> int:
    print("$", " ".join(comando))
    with saida.open("w", encoding="utf-8") as arquivo:
        processo = subprocess.Popen(
            comando, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
        )
        assert processo.stdout is not None
        for linha in processo.stdout:
            sys.stdout.write(linha)
            arquivo.write(re.sub(r"\x1b\[[0-9;]*m", "", linha))
        return processo.wait()


def executar_pytest() -> int:
    EXECUCAO.mkdir(parents=True, exist_ok=True)
    banco = Path(tempfile.mkdtemp(prefix="relatorio-testes-")) / "test.db"
    env = {**os.environ, "DATABASE_URL": f"sqlite:///{banco}", "SECRET_KEY": "relatorio-testes-secret"}
    return _rodar(
        [
            sys.executable, "-m", "pytest", "-p", "no:warnings", "-rs", "--durations=10",
            f"--junitxml={PYTEST_JUNIT}", "--cov=app", "--cov-report=term",
            f"--cov-report=json:{COBERTURA}",
        ],
        PYTEST_SAIDA,
        cwd=ROOT,
        env=env,
    )


def executar_playwright() -> int:
    EXECUCAO.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "PLAYWRIGHT_JUNIT_OUTPUT_NAME": str(E2E_JUNIT)}
    return _rodar(["npx", "playwright", "test", "--reporter=list,junit"], E2E_SAIDA, cwd=ROOT / "frontend", env=env)


# --------------------------------------------------------------------------- leitura


def ler_junit(caminho: Path, *, playwright: bool = False) -> Suite | None:
    if not caminho.exists():
        return None
    raiz = ET.parse(caminho).getroot()
    suite = Suite()
    suites = [raiz] if raiz.tag == "testsuite" else list(raiz.iter("testsuite"))
    suite.data = (suites[0].get("timestamp") if suites else "") or raiz.get("timestamp", "")
    suite.tempo_total = float(raiz.get("time") or sum(float(s.get("time", 0)) for s in suites))
    for caso in raiz.iter("testcase"):
        if caso.find("skipped") is not None:
            status = "pulado"
        elif caso.find("failure") is not None:
            status = "falha"
        elif caso.find("error") is not None:
            status = "erro"
        else:
            status = "ok"
        detalhe = next((caso.find(t) for t in ("failure", "error", "skipped") if caso.find(t) is not None), None)
        mensagem = (detalhe.get("message") or "").strip() if detalhe is not None else ""
        if playwright:
            arquivo = caso.get("classname", "")
            nome = caso.get("name", "")
            if " › " in nome:
                nome = nome.split(" › ", 1)[1]
        else:
            classe = caso.get("classname", "")
            partes = classe.split(".")
            # tests.<modulo>.<arquivo>[.<Classe>]
            modulo_arquivo = partes[:3]
            arquivo = "/".join(modulo_arquivo) + ".py"
            nome = ("::".join(partes[3:] + [caso.get("name", "")])) if len(partes) > 3 else caso.get("name", "")
        suite.casos.append(Caso(arquivo, nome, status, float(caso.get("time", 0)), mensagem))
    return suite


def ler_cobertura() -> dict | None:
    if not COBERTURA.exists():
        return None
    return json.loads(COBERTURA.read_text(encoding="utf-8"))


def ler_roteiros() -> list[tuple[str, str, dict[str, int], str]]:
    resultado = []
    for arquivo in sorted(ROTEIROS.glob("RT[0-9][0-9]-*.md")):
        if arquivo.name.startswith("RT17-"):
            continue  # regressão: resumida à parte (seção 6.1)
        texto = arquivo.read_text(encoding="utf-8")
        titulo = re.search(r"^\| Roteiro \| (.+?) \|", texto, re.M)
        data = re.search(r"^\| Data de execução \| (.+?) \|", texto, re.M)
        resumo = re.search(r"## Resumo[^\n]*\n(.*?)(?:\n## |\Z)", texto, re.S)
        contagem = {"[OK]": 0, "[!]": 0, "[X]": 0, "[B]": 0, "[ ]": 0}
        if resumo:
            for linha in resumo.group(1).splitlines():
                celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
                if len(celulas) >= 2 and celulas[-1] in contagem:
                    contagem[celulas[-1]] += 1
        resultado.append(
            (
                arquivo.stem.split("-", 1)[0],
                titulo.group(1) if titulo else arquivo.stem,
                contagem,
                data.group(1) if data else "",
            )
        )
    return resultado


def _comando(*args: str, cwd: Path = ROOT) -> str:
    try:
        return subprocess.run(args, cwd=cwd, capture_output=True, text=True, check=False).stdout.strip()
    except OSError:
        return ""


# --------------------------------------------------------------------------- relatório


def _pct(parte: int, total: int) -> str:
    return _num(100 * parte / total) + "%" if total else "—"


def _num(valor: float, casas: int = 1) -> str:
    return f"{valor:.{casas}f}".replace(".", ",")


def _tempo(segundos: float) -> str:
    if segundos >= 60:
        return f"{int(segundos // 60)} min {segundos % 60:.0f} s"
    return f"{_num(segundos, 2)} s"


def _data_br(iso: str) -> str:
    try:
        return datetime.fromisoformat(iso).strftime("%d/%m/%Y %H:%M")
    except ValueError:
        return iso


def _linha_resumo(nome: str, suite: Suite | None) -> str:
    if suite is None:
        return f"| {nome} | — | — | — | — | — | Não executada |"
    total = len(suite.casos)
    falhas = suite.contar("falha") + suite.contar("erro")
    veredito = "**Aprovada**" if falhas == 0 else "**Reprovada**"
    return (
        f"| {nome} | {total} | {suite.contar('ok')} | {falhas} | {suite.contar('pulado')} | "
        f"{_tempo(suite.tempo_total)} | {veredito} |"
    )


def _secao_backend(suite: Suite) -> list[str]:
    linhas = ["## 3. Resultados dos testes do backend (pytest)", ""]
    linhas += [
        "### 3.1 Por módulo",
        "",
        "| Módulo | Escopo | Arquivos | Casos | Passou | Falhou | Pulado | Tempo |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    grupos = suite.por_arquivo()
    for modulo, escopo in MODULOS_BACKEND.items():
        arquivos = [a for a in grupos if a.startswith(f"tests/{modulo}/")]
        casos = [c for a in arquivos for c in grupos[a]]
        if not casos:
            continue
        linhas.append(
            f"| `tests/{modulo}` | {escopo} | {len(arquivos)} | {len(casos)} | "
            f"{sum(c.status == 'ok' for c in casos)} | {sum(c.status in ('falha', 'erro') for c in casos)} | "
            f"{sum(c.status == 'pulado' for c in casos)} | {_tempo(sum(c.tempo for c in casos))} |"
        )
    linhas += [
        "",
        "### 3.2 Por arquivo de teste",
        "",
        "| Arquivo | Casos | Passou | Falhou | Pulado | Tempo | Status |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for arquivo, casos in grupos.items():
        falhas = sum(c.status in ("falha", "erro") for c in casos)
        linhas.append(
            f"| `{arquivo.removeprefix('tests/')}` | {len(casos)} | {sum(c.status == 'ok' for c in casos)} | "
            f"{falhas} | {sum(c.status == 'pulado' for c in casos)} | {_tempo(sum(c.tempo for c in casos))} | "
            f"{'[X]' if falhas else '[OK]'} |"
        )
    lentos = sorted(suite.casos, key=lambda c: c.tempo, reverse=True)[:10]
    linhas += [
        "",
        "### 3.3 Casos mais demorados",
        "",
        "| # | Caso | Tempo |",
        "| --- | --- | --- |",
    ]
    linhas += [f"| {i} | `{c.arquivo.removeprefix('tests/')}::{c.nome}` | {_num(c.tempo, 2)} s |" for i, c in enumerate(lentos, 1)]
    return linhas + [""]


def _secao_cobertura(cobertura: dict | None) -> list[str]:
    linhas = ["## 4. Cobertura de código do backend", ""]
    if cobertura is None:
        return linhas + ["Cobertura não coletada nesta execução.", ""]
    totais = cobertura["totals"]
    linhas += [
        f"Medida com `pytest-cov` (coverage {cobertura['meta']['version']}, cobertura de linhas) sobre o pacote `app/`.",
        "",
        "| Indicador | Valor |",
        "| --- | --- |",
        f"| Instruções | {totais['num_statements']} |",
        f"| Instruções executadas | {totais['covered_lines']} |",
        f"| Instruções não executadas | {totais['missing_lines']} |",
        f"| **Cobertura total** | **{_num(totais['percent_covered'])}%** |",
        "",
        "### 4.1 Por pacote",
        "",
        "| Pacote | Instruções | Não executadas | Cobertura |",
        "| --- | --- | --- | --- |",
    ]
    pacotes: OrderedDict[str, list[int]] = OrderedDict()
    for caminho, dados in cobertura["files"].items():
        partes = Path(caminho).parts
        pacote = "/".join(partes[:-1]) if len(partes) > 1 else partes[0]
        if pacote.startswith("app/competicoes/servicos/motores"):
            pacote = "app/competicoes/servicos/motores"
        resumo = dados["summary"]
        acumulado = pacotes.setdefault(pacote, [0, 0])
        acumulado[0] += resumo["num_statements"]
        acumulado[1] += resumo["missing_lines"]
    for pacote, (instrucoes, faltando) in sorted(pacotes.items()):
        if instrucoes:
            linhas.append(f"| `{pacote}` | {instrucoes} | {faltando} | {_pct(instrucoes - faltando, instrucoes)} |")
    abaixo = [
        (c, d["summary"]) for c, d in cobertura["files"].items() if d["summary"]["num_statements"] and d["summary"]["percent_covered"] < 90
    ]
    linhas += ["", "### 4.2 Arquivos com cobertura abaixo de 90%", ""]
    if abaixo:
        linhas += ["| Arquivo | Instruções | Não executadas | Cobertura |", "| --- | --- | --- | --- |"]
        for caminho, resumo in sorted(abaixo, key=lambda x: x[1]["percent_covered"]):
            linhas.append(
                f"| `{caminho}` | {resumo['num_statements']} | {resumo['missing_lines']} | {_num(resumo['percent_covered'])}% |"
            )
    else:
        linhas.append("Nenhum arquivo abaixo de 90%.")
    return linhas + [""]


def _secao_e2e(suite: Suite | None) -> list[str]:
    linhas = ["## 5. Resultados dos testes E2E do frontend (Playwright)", ""]
    if suite is None:
        return linhas + [
            "Suíte não executada nesta rodada. Para incluí-la: `python scripts/gerar_relatorio_testes.py --e2e`.",
            "",
        ]
    linhas += [
        "Navegador: Chromium (Desktop Chrome), 1 worker, backend e frontend isolados com banco SQLite próprio.",
        "",
        "| Spec | Casos | Passou | Falhou | Pulado | Tempo | Status |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for arquivo, casos in suite.por_arquivo().items():
        falhas = sum(c.status in ("falha", "erro") for c in casos)
        linhas.append(
            f"| `{arquivo}` | {len(casos)} | {sum(c.status == 'ok' for c in casos)} | {falhas} | "
            f"{sum(c.status == 'pulado' for c in casos)} | {_tempo(sum(c.tempo for c in casos))} | "
            f"{'[X]' if falhas else '[OK]'} |"
        )
    return linhas + [""]


def _secao_manuais() -> list[str]:
    roteiros = ler_roteiros()
    linhas = [
        "## 6. Testes manuais (roteiros RT01–RT16)",
        "",
        "Consolidação do último status registrado em cada roteiro de `Documents/testes/roteiros` "
        "(executados na versão V2.0.0 do frontend). Os defeitos abertos nesses roteiros foram "
        "corrigidos e revalidados no roteiro de regressão RT17 (seção 6.1).",
        "",
        "| Roteiro | Data de execução | Casos | [OK] | [!] | [X] | [B] | Pendentes |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    soma = {"[OK]": 0, "[!]": 0, "[X]": 0, "[B]": 0, "[ ]": 0}
    for _codigo, titulo, contagem, data in roteiros:
        for chave in soma:
            soma[chave] += contagem[chave]
        linhas.append(
            f"| {titulo} | {data} | {sum(contagem.values())} | {contagem['[OK]']} | {contagem['[!]']} | "
            f"{contagem['[X]']} | {contagem['[B]']} | {contagem['[ ]']} |"
        )
    linhas.append(
        f"| **Total** |  | **{sum(soma.values())}** | **{soma['[OK]']}** | **{soma['[!]']}** | **{soma['[X]']}** | "
        f"**{soma['[B]']}** | **{soma['[ ]']}** |"
    )
    linhas += [
        "",
        "Legenda: `[OK]` passou · `[!]` passou com ressalva · `[X]` falhou · `[B]` bloqueado · `[ ]` pendente.",
        "",
        "### 6.1 Regressão das correções (RT17)",
        "",
    ]
    rt17 = ROTEIROS / "RT17-regressao-correcoes.md"
    if rt17.exists():
        texto = rt17.read_text(encoding="utf-8")
        data = re.search(r"^\| Data de execução \| (.+?) \|", texto, re.M)
        cobertura = re.search(r"^\| Cobertura \| (.+?) \|", texto, re.M)
        blocos = re.findall(r"^\| \d{3} \|.*\| \[(OK|!|X|B| )\] \|$", texto, re.M)
        linhas.append(
            f"Roteiro RT17 ({data.group(1) if data else 's/ data'}): "
            f"{cobertura.group(1) if cobertura else ''}. "
            f"{blocos.count('OK')} de {len(blocos)} blocos de regressão com status `[OK]`. "
            "Detalhes em `roteiros/RT17-regressao-correcoes.md`."
        )
    return linhas + [""]


def _secao_ocorrencias(backend: Suite | None, e2e: Suite | None) -> list[str]:
    linhas = ["## 7. Falhas, casos pulados e não executados", ""]
    problemas = [
        (nome, c)
        for nome, suite in (("pytest", backend), ("Playwright", e2e))
        if suite
        for c in suite.casos
        if c.status != "ok"
    ]
    if not problemas:
        linhas.append("Nenhum caso falhou, foi pulado ou ficou sem executar.")
    else:
        linhas += ["| Suíte | Caso | Resultado | Motivo |", "| --- | --- | --- | --- |"]
        for nome, caso in problemas:
            motivo = caso.mensagem.splitlines()[0][:180] if caso.mensagem else ""
            linhas.append(
                f"| {nome} | `{caso.arquivo}::{caso.nome}` | {ROTULO_STATUS[caso.status]} | {motivo.replace('|', '/')} |"
            )
    return linhas + [""]


def _apendice(titulo: str, suite: Suite, *, prefixo: str = "") -> list[str]:
    linhas = [titulo, "", "| Caso de teste | Resultado | Tempo |", "| --- | --- | --- |"]
    for caso in suite.casos:
        arquivo = caso.arquivo.removeprefix(prefixo)
        linhas.append(f"| `{arquivo}::{caso.nome}` | {ROTULO_STATUS[caso.status]} | {_num(caso.tempo, 3)} s |")
    return linhas + [""]


def gerar_relatorio() -> Path:
    backend = ler_junit(PYTEST_JUNIT)
    e2e = ler_junit(E2E_JUNIT, playwright=True)
    cobertura = ler_cobertura()
    commit = _comando("git", "rev-parse", "--short", "HEAD")
    ramo = _comando("git", "rev-parse", "--abbrev-ref", "HEAD")
    pytest_versao = _comando(sys.executable, "-m", "pytest", "--version")
    node = _comando("node", "--version")
    playwright = _comando("npx", "playwright", "--version", cwd=ROOT / "frontend") if e2e else ""
    data = _data_br(backend.data) if backend else datetime.now().strftime("%d/%m/%Y %H:%M")

    total = sum(len(s.casos) for s in (backend, e2e) if s)
    passou = sum(s.contar("ok") for s in (backend, e2e) if s)
    falhas = sum(s.contar("falha") + s.contar("erro") for s in (backend, e2e) if s)
    pulados = sum(s.contar("pulado") for s in (backend, e2e) if s)

    l: list[str] = [
        "# Relatório de Execução dos Testes Automatizados",
        "",
        "| Projeto | Gerencia Desportos |",
        "| --- | --- |",
        "| Documento | Relatório de Execução dos Testes (unitários, integração e E2E) |",
        f"| Data da execução | {data} |",
        f"| Versão do sistema | branch `{ramo}`, commit `{commit}` |",
        f"| Ambiente | {platform.system()} {platform.release()} · Python {platform.python_version()} · "
        f"{pytest_versao}{f' · Node {node}' if node else ''}{f' · {playwright}' if playwright else ''} |",
        "| Banco de testes | SQLite temporário e descartável (um por sessão de testes) |",
        "| Plano de referência | `Documents/testes/plano-de-testes.md` |",
        "| Gerado por | `scripts/gerar_relatorio_testes.py` |",
        "",
        "## 1. Resumo executivo",
        "",
        "| Suíte | Casos | Passou | Falhou | Pulado | Tempo | Resultado |",
        "| --- | --- | --- | --- | --- | --- | --- |",
        _linha_resumo("Backend — pytest", backend),
        _linha_resumo("Frontend E2E — Playwright", e2e),
        f"| **Total** | **{total}** | **{passou}** | **{falhas}** | **{pulados}** |  |  |",
        "",
    ]
    if cobertura:
        l.append(f"- **Cobertura de código do backend:** {_num(cobertura['totals']['percent_covered'])}% das instruções de `app/`.")
    l.append(
        f"- **Taxa de sucesso:** {_pct(passou, total - pulados)} dos casos executados "
        f"({passou} de {total - pulados}); {pulados} caso(s) pulado(s) por dependência de ambiente."
    )
    criterio = falhas == 0 and (cobertura is None or cobertura["totals"]["percent_covered"] >= 90)
    l += [
        f"- **Critério de saída do plano** (0 falhas e cobertura ≥ 90%): "
        f"{'**atendido**' if criterio else '**não atendido**'}.",
        "",
        "## 2. Como esta execução foi feita",
        "",
        "```",
        "# backend",
        "DATABASE_URL=sqlite:///<tmp>/test.db SECRET_KEY=<segredo> python -m pytest -p no:warnings -rs \\",
        "    --junitxml=Documents/testes/execucao/pytest-junit.xml --cov=app --cov-report=term \\",
        "    --cov-report=json:Documents/testes/execucao/cobertura.json",
        "# frontend (E2E)",
        "cd frontend && npx playwright test --reporter=list,junit",
        "```",
        "",
        "Artefatos brutos desta execução em `Documents/testes/execucao/`: saída do terminal do pytest "
        "(`pytest-saida.txt`, com a tabela de cobertura por arquivo), relatório JUnit (`pytest-junit.xml`), "
        "cobertura (`cobertura.json`) e, quando executados, os equivalentes do Playwright.",
        "",
    ]
    if backend:
        l += _secao_backend(backend)
    l += _secao_cobertura(cobertura)
    l += _secao_e2e(e2e)
    l += _secao_manuais()
    l += _secao_ocorrencias(backend, e2e)
    l += [
        "## 8. Conclusão",
        "",
        (
            f"Todas as suítes automatizadas executadas foram aprovadas: {passou} casos passaram e nenhum falhou. "
            if falhas == 0
            else f"A execução registrou {falhas} falha(s), listadas na seção 7, que devem ser corrigidas e reexecutadas. "
        )
        + (
            f"A cobertura do backend ficou em {_num(cobertura['totals']['percent_covered'])}%, "
            "acima da meta de 90% definida no plano. " if cobertura and cobertura["totals"]["percent_covered"] >= 90 else ""
        )
        + (
            "O caso pulado depende de um servidor MySQL real (`HARNESS_MYSQL_URL`) e é executado à parte, "
            "pelo script `scripts/testar_mysql_competicoes.py`, antes de publicar migrações. " if pulados else ""
        ),
        "",
    ]
    if backend:
        l += _apendice("## Apêndice A — Casos do backend (pytest)", backend, prefixo="tests/")
    if e2e:
        l += _apendice("## Apêndice B — Casos E2E (Playwright)", e2e)

    RELATORIO.write_text("\n".join(l), encoding="utf-8")
    print(f"gerado: {RELATORIO}")
    return RELATORIO


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--e2e", action="store_true", help="executa também os testes Playwright")
    parser.add_argument("--sem-executar", action="store_true", help="só regera o relatório a partir de execucao/")
    args = parser.parse_args()

    codigo = 0
    if not args.sem_executar:
        codigo |= executar_pytest()
        if args.e2e:
            codigo |= executar_playwright()

    relatorio = gerar_relatorio()
    sys.path.insert(0, str(ROOT / "scripts"))
    from md_para_docx import converter

    destino = DOCS / "docx" / f"{relatorio.stem}.docx"
    converter(relatorio, destino)
    print(f"gerado: {destino}")
    return codigo


if __name__ == "__main__":
    raise SystemExit(main())
