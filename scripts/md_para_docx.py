"""Converte os documentos de teste em Markdown para .docx.

Cobre o subconjunto de Markdown usado em ``Documents/testes``: títulos, parágrafos,
listas (com marcadores e numeradas), tabelas, blocos de código, citações e os
realces em linha ``**negrito**``, ``*itálico*`` e ```código```.

Uso:

    pip install python-docx
    python scripts/md_para_docx.py <entrada.md> [<saida.docx>]

Sem ``saida``, grava em ``docx/<nome>.docx`` ao lado do arquivo de entrada.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONTE = "Calibri"
FONTE_CODIGO = "Consolas"
COR_TITULO = RGBColor(0x1F, 0x3A, 0x5F)
COR_CABECALHO_TABELA = "D9E2F3"

INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*\s][^*]*\*)")
LINHA_TABELA = re.compile(r"^\s*\|.*\|\s*$")
SEPARADOR_TABELA = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
LISTA = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")


def _sombrear(celula, cor: str) -> None:
    propriedades = celula._tc.get_or_add_tcPr()
    sombra = OxmlElement("w:shd")
    sombra.set(qn("w:val"), "clear")
    sombra.set(qn("w:color"), "auto")
    sombra.set(qn("w:fill"), cor)
    propriedades.append(sombra)


def _repetir_cabecalho(linha) -> None:
    propriedades = linha._tr.get_or_add_trPr()
    marcador = OxmlElement("w:tblHeader")
    marcador.set(qn("w:val"), "true")
    propriedades.append(marcador)


def _texto_em_linha(paragrafo, texto: str, *, negrito: bool = False, tamanho: Pt | None = None) -> None:
    for parte in INLINE.split(texto):
        if not parte:
            continue
        if parte.startswith("**") and parte.endswith("**"):
            run = paragrafo.add_run(parte[2:-2])
            run.bold = True
        elif parte.startswith("`") and parte.endswith("`"):
            run = paragrafo.add_run(parte[1:-1])
            run.font.name = FONTE_CODIGO
            run.font.size = Pt(9)
            run.bold = negrito
        elif parte.startswith("*") and parte.endswith("*") and len(parte) > 2:
            run = paragrafo.add_run(parte[1:-1])
            run.italic = True
            run.bold = negrito
        else:
            run = paragrafo.add_run(parte.replace("\\|", "|"))
            run.bold = negrito
        if tamanho is not None:
            run.font.size = tamanho


def _celulas(linha: str) -> list[str]:
    conteudo = linha.strip()
    if conteudo.startswith("|"):
        conteudo = conteudo[1:]
    if conteudo.endswith("|"):
        conteudo = conteudo[:-1]
    partes = re.split(r"(?<!\\)\|", conteudo)
    return [p.strip() for p in partes]


def _tabela(documento, linhas: list[str]) -> None:
    cabecalho = _celulas(linhas[0])
    corpo = [_celulas(l) for l in linhas[2:]] if len(linhas) > 1 and SEPARADOR_TABELA.match(linhas[1]) else [
        _celulas(l) for l in linhas[1:]
    ]
    colunas = len(cabecalho)
    tabela = documento.add_table(rows=1 + len(corpo), cols=colunas)
    tabela.style = "Table Grid"
    tabela.alignment = WD_TABLE_ALIGNMENT.CENTER
    tamanho = Pt(9) if colunas >= 4 or len(corpo) > 30 else Pt(10)
    for indice, texto in enumerate(cabecalho):
        celula = tabela.rows[0].cells[indice]
        _sombrear(celula, COR_CABECALHO_TABELA)
        _texto_em_linha(celula.paragraphs[0], texto, negrito=True, tamanho=tamanho)
    _repetir_cabecalho(tabela.rows[0])
    for numero, valores in enumerate(corpo, start=1):
        for indice in range(colunas):
            texto = valores[indice] if indice < len(valores) else ""
            _texto_em_linha(tabela.rows[numero].cells[indice].paragraphs[0], texto, tamanho=tamanho)
    documento.add_paragraph()


def _codigo(documento, linhas: list[str]) -> None:
    paragrafo = documento.add_paragraph()
    paragrafo.paragraph_format.left_indent = Cm(0.5)
    run = paragrafo.add_run("\n".join(linhas))
    run.font.name = FONTE_CODIGO
    run.font.size = Pt(8.5)


def converter(origem: Path, destino: Path) -> None:
    documento = Document()
    secao = documento.sections[0]
    secao.left_margin = secao.right_margin = Cm(2)
    secao.top_margin = secao.bottom_margin = Cm(2)
    normal = documento.styles["Normal"]
    normal.font.name = FONTE
    normal.font.size = Pt(11)
    for nivel in range(1, 5):
        estilo = documento.styles[f"Heading {nivel}"]
        estilo.font.name = FONTE
        estilo.font.color.rgb = COR_TITULO

    linhas = origem.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        if not linha.strip():
            i += 1
            continue
        if linha.startswith("```"):
            bloco = []
            i += 1
            while i < len(linhas) and not linhas[i].startswith("```"):
                bloco.append(linhas[i])
                i += 1
            _codigo(documento, bloco)
            i += 1
            continue
        titulo = re.match(r"^(#{1,4})\s+(.*)$", linha)
        if titulo:
            nivel = len(titulo.group(1))
            if nivel == 1:
                paragrafo = documento.add_heading(level=0)
                paragrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                paragrafo = documento.add_heading(level=nivel - 1)
            _texto_em_linha(paragrafo, titulo.group(2))
            i += 1
            continue
        if LINHA_TABELA.match(linha):
            bloco = []
            while i < len(linhas) and LINHA_TABELA.match(linhas[i]):
                bloco.append(linhas[i])
                i += 1
            _tabela(documento, bloco)
            continue
        if linha.strip() in ("---", "***"):
            i += 1
            continue
        item = LISTA.match(linha)
        if item:
            recuo = len(item.group(1).expandtabs(2)) // 2
            numerada = item.group(2)[0].isdigit()
            estilo = "List Number" if numerada else "List Bullet"
            if recuo:
                estilo += " 2"
            paragrafo = documento.add_paragraph(style=estilo)
            _texto_em_linha(paragrafo, item.group(3))
            i += 1
            continue
        if linha.startswith(">"):
            paragrafo = documento.add_paragraph(style="Intense Quote")
            _texto_em_linha(paragrafo, linha.lstrip("> ").strip())
            i += 1
            continue
        texto = [linha.strip()]
        i += 1
        while (
            i < len(linhas)
            and linhas[i].strip()
            and not re.match(r"^(#{1,4}\s|```|>|\s*\|)", linhas[i])
            and not LISTA.match(linhas[i])
        ):
            texto.append(linhas[i].strip())
            i += 1
        _texto_em_linha(documento.add_paragraph(), " ".join(texto))

    destino.parent.mkdir(parents=True, exist_ok=True)
    documento.save(destino)


def main(argv: list[str]) -> int:
    if not argv or len(argv) > 2:
        print(__doc__)
        return 2
    origem = Path(argv[0])
    destino = Path(argv[1]) if len(argv) == 2 else origem.parent / "docx" / f"{origem.stem}.docx"
    converter(origem, destino)
    print(f"gerado: {destino}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
