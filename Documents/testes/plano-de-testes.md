# Plano de Testes – Gerencia Desportos (SMCE)

| Projeto | Gerencia Desportos — SMCE (Sistema para Matrícula e Controle Esportivo) |
| --- | --- |
| Documento | Plano (Projeto) de Testes |
| Versão | V2.0.0 (substitui o "Plano de Testes Unitários e Funcionais" V1.0.0, em `Documents/academico`) |
| Data | 29/11/2026 |
| Base de requisitos | ERS PRAXIS atualizada (`Documents/academico/praxis-atualizado.docx`), casos de uso UC01–UC20 |
| Autores | Eduardo Ferreira de Brito Matos, Ian Carlo de Lima Pedroso, Dante, Yuri, João Pedro |
| Responsável | Elymar Pereira Cabral |

## 1. Objetivo

Definir o que é testado no Gerencia Desportos, em quais níveis, com quais ferramentas, em que ambiente e
com quais critérios de aprovação. O plano cobre os testes automatizados (unitários, de integração, de
API, de schema/migração e E2E do frontend) e os testes manuais documentados nos roteiros RT01–RT17.

Os resultados de cada execução ficam registrados em:

- **Testes automatizados:** `Documents/testes/relatorio-execucao-testes.md` (e `.docx`), gerado por `scripts/gerar_relatorio_testes.py`;
- **Testes manuais:** `Documents/testes/roteiros/RTxx-*.md` (e `.docx` em `roteiros/docx`), com evidências em `roteiros/evidencias`.

## 2. Escopo

### 2.1 Dentro do escopo

| Área | Funcionalidades | Casos de uso |
| --- | --- | --- |
| Acesso | Login, troca de senha (inclusive obrigatória), perfis administrador, coordenador e professor, gestão de usuários | UC01, UC07 |
| Escolinha | Professores, modalidades, turmas, alunos (com foto e documentos), matrículas, frequência, área do professor, dashboard | UC02–UC06, UC12, UC13, UC18 |
| Competições | Eventos, competições e edições, equipes e elencos, geração de tabela (pontos corridos, grupos, mata-mata), agendamento, placar, súmula detalhada, classificação e desempates, disciplina e suspensões | UC08–UC11, UC14, UC19, UC20 |
| Portal público | Vitrine, tabela, resultados, agenda de jogos e eventos, sem login | UC15–UC17 |
| Banco de dados | Schema, chaves estrangeiras, unicidades, migrações Alembic (upgrade/downgrade), compatibilidade SQLite × MySQL | — |
| Interface | Casca da aplicação, componentes de UI, tema claro/escuro | — |

### 2.2 Fora do escopo

- Testes de carga, estresse e desempenho (não há requisito não funcional de volume definido);
- Testes de segurança ofensivos (pentest). A segurança é coberta por testes de autenticação, autorização por perfil e allowlist de campos públicos;
- Layout em celular: o frontend atual foi projetado para desktop (as capturas de 390 px em `Documents/design` são apenas referência visual);
- Infraestrutura de produção (Render/Vercel): validada pelo pipeline de deploy, não por casos de teste.

## 3. Estratégia e níveis de teste

| Nível | O que valida | Ferramenta | Onde fica | Quem executa |
| --- | --- | --- | --- | --- |
| Unitário | Regras de negócio isoladas: serviços da escolinha, utilitários, segurança (hash/JWT), contratos Pydantic e os **motores puros** de competições (chaveamento, avanço, classificação, súmula, disciplina) | pytest | `tests/escolinha/test_unit_services.py`, `test_utils.py`, `test_security.py`, `tests/competicoes/test_motor_*.py`, `test_contratos_*.py` | Automático (dev e CI) |
| Integração de serviço | Serviços com banco real (SQLite): transações, cascatas, travas, ciclo de vida da edição | pytest + SQLAlchemy | `tests/competicoes/test_servico_*.py`, `test_organizacao.py`, `test_elencos*.py`, `test_exclusao_cascata.py`, `test_preservacao.py` | Automático |
| API (integração HTTP) | Endpoints FastAPI: status HTTP, validação 422, autorização por perfil (401/403), formato das respostas | pytest + `fastapi.testclient` (httpx) | `tests/escolinha/test_routers_*.py`, `test_integration_fluxo*.py`, `tests/competicoes/test_publico_api.py`, `test_e2e_fatia*.py` | Automático |
| Schema e migração | Tabelas, FKs compostas, CHECKs, unicidades; cadeia Alembic upgrade/downgrade; paridade do schema com MySQL | pytest + Alembic | `tests/competicoes/test_schema*.py`, `tests/migracoes/` | Automático (MySQL: manual, ver 5.3) |
| Regressão | Cada defeito (DF) e divergência (PD) encontrado nos roteiros manuais vira um teste automatizado com o código do defeito no nome/docstring | pytest + Playwright | `*_correcoes.py`, `test_revisao_estabilidade.py`, `e2e/correcoes-*.spec.ts` | Automático |
| E2E (sistema) | Fluxos completos na interface: login, cadastros, competições, súmula, portal, tema | Playwright (Chromium) | `frontend/e2e/*.spec.ts` | Automático (dev) |
| Sistema manual | Roteiros por tela com casos, passos, resultado esperado, evidência e status | Roteiros Markdown/DOCX | `Documents/testes/roteiros/RT01`–`RT16` | Equipe (ver cada roteiro) |
| Regressão manual | Revalidação de todos os DF/PD dos roteiros após as correções | Roteiro RT17 | `roteiros/RT17-regressao-correcoes.md` | Equipe |
| Estático | Tipagem e build de produção do frontend | `tsc --noEmit`, `next build`, ESLint | `frontend/` | Automático (CI) |

### 3.1 Técnicas de projeto de casos

- **Partição de equivalência e valores-limite:** campos obrigatórios, tamanhos de arquivo (limite de 5 MB para foto/documento), tipos de arquivo aceitos (PNG/JPG/WEBP/PDF), datas fora do período da edição, quantidade mínima de equipes por formato;
- **Tabela de decisão:** permissões por perfil × operação (administrador, coordenador, professor, anônimo);
- **Transição de estados:** ciclo de vida da edição (rascunho → tabela gerada → em andamento → encerrada), partida (agendada → finalizada → reaberta com justificativa), suspensões (aplicada → cumprida);
- **Casos de borda dos motores:** número ímpar de equipes, folgas (byes) no mata-mata, final única, empate em todos os critérios de desempate, gol contra, W.O.;
- **Teste de contrato:** toda mensagem de erro do domínio em português e sem enum cru (`test_mensagens_acentuadas.py`); todo campo exposto pelo portal público precisa estar na allowlist (`test_publico_allowlist.py`);
- **Teste de regressão orientado a defeito:** um teste por defeito corrigido, referenciando o código DF-RTxx-nn / PD-RTxx-nn.

## 4. Organização da suíte automatizada

### 4.1 Backend (`tests/`)

| Pasta | Escopo | Arquivos | Casos de teste* |
| --- | --- | --- | --- |
| `tests/escolinha` | Alunos, professores, turmas, modalidades, matrículas, presenças, autenticação, segurança | 12 | 97 |
| `tests/competicoes` | Eventos, competições, edições, elencos, disputa, partidas, súmula, classificação, disciplina, portal, exclusão | 33 | 473 |
| `tests/migracoes` | Cadeia Alembic, migração de remoção do perfil assistente, harness MySQL | 3 | 26 |

\* Contagem de casos coletados pelo pytest (inclui parametrizações) na execução de 29/11/2026.

**Isolamento de dados:** cada sessão de testes cria um SQLite descartável em diretório temporário
(`tmp_path_factory`); na escolinha, cada teste roda dentro de uma transação desfeita ao final; em
competições, as conexões ligam `PRAGMA foreign_keys=ON` e o schema vem da cadeia Alembic (não de
`create_all`), para que as restrições testadas sejam as mesmas da produção. Os testes nunca tocam o
banco de desenvolvimento (verificado por `test_conftest_isolamento.py`).

**Marcadores:** `mysql` — exige servidor MySQL-compatível em `HARNESS_MYSQL_URL`; sem a variável o caso é pulado.

### 4.2 Frontend (`frontend/e2e`)

| Grupo | Specs |
| --- | --- |
| Estrutura e UI | `estrutura`, `ui`, `tema`, `correcoes-shell` |
| Escolinha | `correcoes-alunos`, `correcoes-escolinha` |
| Competições | `organizacao`, `elencos`, `jogos`, `sumula`, `classificacao`, `disciplina`, `exclusao` e respectivos `correcoes-*` |
| Portal público | `portal`, `correcoes-portal` |

O Playwright sobe automaticamente o backend FastAPI (porta própria, banco SQLite recriado a cada
execução por `e2e/setup-db.py`) e o frontend Next.js, sem reaproveitar servidores em execução.

## 5. Ambiente de teste

### 5.1 Software

| Item | Versão / configuração |
| --- | --- |
| Python | 3.12 |
| Dependências do backend | `requirements.txt` + `pytest`, `pytest-cov`, `httpx`, `pytest-asyncio` |
| Banco nos testes automatizados | SQLite temporário |
| Banco nos testes manuais | MySQL 8 de desenvolvimento |
| Node.js | 22 (CI) / 24 (local) |
| Navegador E2E | Chromium do Playwright (Desktop Chrome) |
| Navegador manual | Chrome, janela 1440×900 |

### 5.2 Como executar

```
# Backend — a partir da raiz do repositório
python -m venv .venv && .venv/bin/pip install -r requirements.txt pytest pytest-cov httpx pytest-asyncio
DATABASE_URL=sqlite:///./test.db SECRET_KEY=teste .venv/bin/python -m pytest

# Frontend — E2E
cd frontend && npm ci && npx playwright install --with-deps chromium && npx playwright test

# Relatório de execução (pytest + cobertura; --e2e inclui o Playwright)
.venv/bin/pip install python-docx
.venv/bin/python scripts/gerar_relatorio_testes.py --e2e
```

### 5.3 Teste contra MySQL real

Antes de publicar migrações, executar `scripts/testar_mysql_competicoes.py` (ou o pytest com
`HARNESS_MYSQL_URL` definido) contra um servidor MySQL/TiDB sem banco criado, para comparar o schema
gerado pelo Alembic com o metadata ORM e validar as cascatas no dialeto de produção.

### 5.4 Integração contínua

O GitHub Actions (`.github/workflows/ci-cd.yml`) executa, em todo push e pull request para a `main`:
a suíte pytest com cobertura, o `tsc --noEmit` e o `npm run build` do frontend. O deploy (Render) só
é disparado em push na `main` com os dois jobs verdes.

## 6. Critérios

### 6.1 Critérios de entrada

- Código da funcionalidade integrado na branch a ser testada;
- Migrações Alembic criadas para toda mudança de schema;
- Para roteiros manuais: ambiente local no ar, massa de teste descrita no próprio roteiro.

### 6.2 Critérios de aprovação de um caso

- **Automatizado:** o caso passa (verde) sem `xfail` não justificado;
- **Manual:** o resultado obtido coincide com o esperado (`[OK]`). `[!]` (passou com ressalva) exige registro de divergência (PD) ou defeito (DF) de severidade baixa.

### 6.3 Critérios de saída (liberação)

| Critério | Meta |
| --- | --- |
| Casos automatizados com falha | 0 |
| Cobertura de linhas do backend (`app/`) | ≥ 90% |
| Defeitos de severidade Alta ou Média abertos | 0 |
| Roteiros manuais RT01–RT16 | Executados, com todos os DF revalidados no RT17 |
| Typecheck e build do frontend | Sem erros |

### 6.4 Critérios de suspensão

A execução é suspensa quando o ambiente impede a avaliação (servidor fora do ar, migração quebrada,
falha de infraestrutura do navegador) — os casos afetados recebem `[B]` (bloqueado) nos roteiros ou
são reportados como "não executados" no relatório, nunca como aprovados.

## 7. Gestão de defeitos

| Severidade | Definição |
| --- | --- |
| Alta | Impede a operação, perde ou corrompe dados, ou viola regra de negócio central (ex.: classificação errada) |
| Média | Funciona com contorno, mensagem incorreta, comportamento inconsistente entre telas |
| Baixa | Cosmético, texto, alinhamento, usabilidade |

Fluxo: o defeito é registrado no roteiro com o código **DF-RTxx-nn** (ou **PD-RTxx-nn** quando é uma
divergência entre especificação e implementação a decidir) → corrigido com um teste de regressão
automatizado que cita o código → revalidado no RT17 → status do roteiro atualizado.

## 8. Rastreabilidade (caso de uso × testes)

| Caso de uso | Testes automatizados (backend) | E2E | Roteiro manual |
| --- | --- | --- | --- |
| UC01 Fazer login / alterar senha | `test_auth.py`, `test_auth_correcoes.py`, `test_security.py`, `test_integration_fluxo1_auth.py` | `estrutura`, `correcoes-shell` | RT08 |
| UC02 Gerenciar professores | `test_routers_all.py`, `test_routers_coverage.py`, `test_unit_services.py` | `correcoes-escolinha` | RT02 |
| UC03 Gerenciar modalidades | `test_routers_*.py`, `test_unit_services.py` | `correcoes-escolinha` | RT04 |
| UC04 Gerenciar turmas | `test_routers_*.py`, `test_unit_services.py`, `test_integration_fluxo2_alocacao.py` | `correcoes-escolinha` | RT03 |
| UC05 Gerenciar alunos | `test_alunos.py`, `test_alunos_correcoes.py`, `test_routers_*.py` | `correcoes-alunos` | RT01 |
| UC06 Visualizar dashboard | `test_routers_coverage.py` | `correcoes-escolinha` | RT07 |
| UC07 Gerenciar contas de usuário | `test_auth_correcoes.py`, `tests/migracoes/test_remove_perfil_assistente.py` | `correcoes-escolinha` | RT06 |
| UC08 Gerenciar eventos | `test_organizacao.py`, `test_eventos_correcoes.py`, `test_exclusao_cascata.py` | `organizacao`, `correcoes-eventos`, `exclusao` | RT15 |
| UC09 Gerenciar competições e edições | `test_organizacao.py`, `test_servico_ciclo_vida_desempate.py`, `test_preservacao.py` | `organizacao`, `correcoes-classificacao` | RT09, RT10 |
| UC10 Gerenciar equipes e elencos | `test_elencos.py`, `test_elencos_correcoes.py` | `elencos`, `correcoes-elencos` | RT11 |
| UC11 Agendar e registrar partidas | `test_servico_partidas.py`, `test_agendamento_correcoes.py`, `test_servico_disputa.py`, `test_motor_chaveamento.py`, `test_motor_avanco.py` | `jogos`, `correcoes-jogos` | RT12 |
| UC12 Visualizar minhas turmas | `test_routers_coverage.py` | — | RT08 |
| UC13 Lançar frequência | `test_routers_all.py`, `test_unit_services.py` (presenças) | — | RT03 |
| UC14 Gerenciar súmula | `test_servico_sumula.py`, `test_motor_sumula.py`, `test_disciplina_correcoes.py` | `sumula`, `correcoes-jogos` | RT12 |
| UC15 Visualizar tabela de competição | `test_publico_api.py`, `test_publico_allowlist.py`, `test_chaveamento_correcoes.py` | `portal`, `correcoes-portal` | RT16 |
| UC16 Visualizar resultados | `test_publico_api.py` | `portal` | RT16 |
| UC17 Visualizar agenda | `test_publico_api.py` | `portal`, `correcoes-portal` | RT16 |
| UC18 Gerenciar matrículas | `test_routers_*.py`, `test_integration_fluxo2_alocacao.py` | `correcoes-escolinha` | RT05 |
| UC19 Classificação e desempates | `test_motor_classificacao.py`, `test_servico_classificacao.py`, `test_classificacao_correcoes.py`, `test_servico_ciclo_vida_desempate.py` | `classificacao`, `correcoes-classificacao` | RT13 |
| UC20 Disciplina e suspensões | `test_motor_disciplina.py`, `test_servico_disciplina.py`, `test_disciplina_correcoes.py` | `disciplina`, `correcoes-disciplina` | RT14 |
| Transversal: schema e migrações | `test_schema*.py`, `tests/migracoes/*` | — | RT17 (bloco 010) |
| Transversal: mensagens e contratos | `test_mensagens_acentuadas.py`, `test_contratos_*.py` | `ui`, `tema` | RT17 (bloco 001) |

## 9. Cronograma e entregáveis

| Entregável | Momento | Local |
| --- | --- | --- |
| Suíte automatizada verde | A cada push/PR (CI) | GitHub Actions |
| Relatório de execução dos testes automatizados | A cada entrega/versão | `Documents/testes/relatorio-execucao-testes.md` e `docx/` |
| Roteiros manuais executados | A cada versão do frontend | `Documents/testes/roteiros/` |
| Roteiro de regressão | Após corrigir os defeitos dos roteiros | `roteiros/RT17-regressao-correcoes.md` |

O cronograma geral do projeto está em `Documents/academico/Cronograma de execução.odt`.

## 10. Riscos

| Risco | Impacto | Mitigação |
| --- | --- | --- |
| Diferenças de comportamento SQLite × MySQL (FKs, cascatas, tipos) | Teste verde e produção quebrada | Schema dos testes vem do Alembic; FKs ligadas no SQLite; harness MySQL antes de publicar migrações |
| E2E dependem de bibliotecas do sistema para o Chromium | Suíte E2E não executa em máquinas novas | `npx playwright install --with-deps chromium`; execução registrada como "não executada" no relatório |
| E2E não rodam no CI | Regressão visual chegar à `main` | Execução local obrigatória antes do merge de mudanças no frontend; candidato a job futuro no CI |
| Massa de teste manual alterada entre roteiros | Resultados não reprodutíveis | Massa descrita em cada roteiro e limpeza registrada no RT17 |
