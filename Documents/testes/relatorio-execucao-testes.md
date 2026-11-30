# Relatório de Execução dos Testes Automatizados

| Projeto | Gerencia Desportos |
| --- | --- |
| Documento | Relatório de Execução dos Testes (unitários, integração e E2E) |
| Data da execução | 30/11/2026 00:33 |
| Versão do sistema | branch `main`, commit `4e2147d` |
| Ambiente | Linux 6.18.58.1-microsoft-standard-WSL2 · Python 3.12.3 · pytest 9.2.0 · Node v24.20.0 · Version 1.64.1 |
| Banco de testes | SQLite temporário e descartável (um por sessão de testes) |
| Plano de referência | `Documents/testes/plano-de-testes.md` |
| Gerado por | `scripts/gerar_relatorio_testes.py` |

## 1. Resumo executivo

| Suíte | Casos | Passou | Falhou | Pulado | Tempo | Resultado |
| --- | --- | --- | --- | --- | --- | --- |
| Backend — pytest | 596 | 595 | 0 | 1 | 1 min 25 s | **Aprovada** |
| Frontend E2E — Playwright | 100 | 100 | 0 | 0 | 2 min 47 s | **Aprovada** |
| **Total** | **696** | **695** | **0** | **1** |  |  |

- **Cobertura de código do backend:** 95,3% das instruções de `app/`.
- **Taxa de sucesso:** 100,0% dos casos executados (695 de 695); 1 caso(s) pulado(s) por dependência de ambiente.
- **Critério de saída do plano** (0 falhas e cobertura ≥ 90%): **atendido**.

## 2. Como esta execução foi feita

```
# backend
DATABASE_URL=sqlite:///<tmp>/test.db SECRET_KEY=<segredo> python -m pytest -p no:warnings -rs \
    --junitxml=Documents/testes/execucao/pytest-junit.xml --cov=app --cov-report=term \
    --cov-report=json:Documents/testes/execucao/cobertura.json
# frontend (E2E)
cd frontend && npx playwright test --reporter=list,junit
```

Artefatos brutos desta execução em `Documents/testes/execucao/`: saída do terminal do pytest (`pytest-saida.txt`, com a tabela de cobertura por arquivo), relatório JUnit (`pytest-junit.xml`), cobertura (`cobertura.json`) e, quando executados, os equivalentes do Playwright.

## 3. Resultados dos testes do backend (pytest)

### 3.1 Por módulo

| Módulo | Escopo | Arquivos | Casos | Passou | Falhou | Pulado | Tempo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `tests/escolinha` | Escolinha (alunos, professores, turmas, modalidades, matrículas, autenticação) | 12 | 97 | 97 | 0 | 0 | 31,32 s |
| `tests/competicoes` | Competições (eventos, edições, elencos, disputa, partidas, súmula, disciplina, portal) | 33 | 473 | 473 | 0 | 0 | 41,42 s |
| `tests/migracoes` | Migrações do banco (Alembic) e harness MySQL | 3 | 26 | 25 | 0 | 1 | 6,55 s |

### 3.2 Por arquivo de teste

| Arquivo | Casos | Passou | Falhou | Pulado | Tempo | Status |
| --- | --- | --- | --- | --- | --- | --- |
| `competicoes/test_agendamento_correcoes.py` | 6 | 6 | 0 | 0 | 2,00 s | [OK] |
| `competicoes/test_chaveamento_correcoes.py` | 4 | 4 | 0 | 0 | 1,37 s | [OK] |
| `competicoes/test_classificacao_correcoes.py` | 6 | 6 | 0 | 0 | 2,14 s | [OK] |
| `competicoes/test_contratos_correcoes.py` | 7 | 7 | 0 | 0 | 2,57 s | [OK] |
| `competicoes/test_contratos_infra.py` | 58 | 58 | 0 | 0 | 0,56 s | [OK] |
| `competicoes/test_disciplina_correcoes.py` | 11 | 11 | 0 | 0 | 4,43 s | [OK] |
| `competicoes/test_e2e_fatia1.py` | 4 | 4 | 0 | 0 | 0,71 s | [OK] |
| `competicoes/test_e2e_fatia2.py` | 3 | 3 | 0 | 0 | 1,00 s | [OK] |
| `competicoes/test_e2e_fatia3.py` | 3 | 3 | 0 | 0 | 1,96 s | [OK] |
| `competicoes/test_elencos.py` | 25 | 25 | 0 | 0 | 1,45 s | [OK] |
| `competicoes/test_elencos_correcoes.py` | 9 | 9 | 0 | 0 | 1,32 s | [OK] |
| `competicoes/test_eventos_correcoes.py` | 17 | 17 | 0 | 0 | 4,26 s | [OK] |
| `competicoes/test_exclusao_cascata.py` | 12 | 12 | 0 | 0 | 1,99 s | [OK] |
| `competicoes/test_mensagens_acentuadas.py` | 49 | 49 | 0 | 0 | 0,46 s | [OK] |
| `competicoes/test_motor_avanco.py` | 12 | 12 | 0 | 0 | 0,00 s | [OK] |
| `competicoes/test_motor_chaveamento.py` | 26 | 26 | 0 | 0 | 0,02 s | [OK] |
| `competicoes/test_motor_classificacao.py` | 12 | 12 | 0 | 0 | 0,02 s | [OK] |
| `competicoes/test_motor_disciplina.py` | 9 | 9 | 0 | 0 | 0,01 s | [OK] |
| `competicoes/test_motor_sumula.py` | 16 | 16 | 0 | 0 | 0,01 s | [OK] |
| `competicoes/test_organizacao.py` | 31 | 31 | 0 | 0 | 1,21 s | [OK] |
| `competicoes/test_preservacao.py` | 14 | 14 | 0 | 0 | 3,54 s | [OK] |
| `competicoes/test_publico_allowlist.py` | 4 | 4 | 0 | 0 | 0,00 s | [OK] |
| `competicoes/test_publico_api.py` | 13 | 13 | 0 | 0 | 1,14 s | [OK] |
| `competicoes/test_revisao_estabilidade.py` | 12 | 12 | 0 | 0 | 1,58 s | [OK] |
| `competicoes/test_schema.py` | 21 | 21 | 0 | 0 | 0,30 s | [OK] |
| `competicoes/test_schema_fatia2.py` | 15 | 15 | 0 | 0 | 0,27 s | [OK] |
| `competicoes/test_schema_fatia3.py` | 10 | 10 | 0 | 0 | 0,36 s | [OK] |
| `competicoes/test_servico_ciclo_vida_desempate.py` | 8 | 8 | 0 | 0 | 0,78 s | [OK] |
| `competicoes/test_servico_classificacao.py` | 10 | 10 | 0 | 0 | 0,33 s | [OK] |
| `competicoes/test_servico_disciplina.py` | 5 | 5 | 0 | 0 | 1,09 s | [OK] |
| `competicoes/test_servico_disputa.py` | 13 | 13 | 0 | 0 | 1,10 s | [OK] |
| `competicoes/test_servico_partidas.py` | 17 | 17 | 0 | 0 | 1,52 s | [OK] |
| `competicoes/test_servico_sumula.py` | 11 | 11 | 0 | 0 | 1,94 s | [OK] |
| `escolinha/test_alunos.py` | 1 | 1 | 0 | 0 | 0,91 s | [OK] |
| `escolinha/test_alunos_correcoes.py` | 9 | 9 | 0 | 0 | 6,96 s | [OK] |
| `escolinha/test_auth.py` | 2 | 2 | 0 | 0 | 0,88 s | [OK] |
| `escolinha/test_auth_correcoes.py` | 5 | 5 | 0 | 0 | 4,46 s | [OK] |
| `escolinha/test_conftest_isolamento.py` | 2 | 2 | 0 | 0 | 0,00 s | [OK] |
| `escolinha/test_integration_fluxo1_auth.py` | 1 | 1 | 0 | 0 | 1,89 s | [OK] |
| `escolinha/test_integration_fluxo2_alocacao.py` | 1 | 1 | 0 | 0 | 0,73 s | [OK] |
| `escolinha/test_routers_all.py` | 8 | 8 | 0 | 0 | 4,51 s | [OK] |
| `escolinha/test_routers_coverage.py` | 11 | 11 | 0 | 0 | 10,16 s | [OK] |
| `escolinha/test_security.py` | 11 | 11 | 0 | 0 | 0,67 s | [OK] |
| `escolinha/test_unit_services.py` | 41 | 41 | 0 | 0 | 0,13 s | [OK] |
| `escolinha/test_utils.py` | 5 | 5 | 0 | 0 | 0,01 s | [OK] |
| `migracoes/test_harness_mysql.py` | 14 | 13 | 0 | 1 | 1,93 s | [OK] |
| `migracoes/test_remove_perfil_assistente.py` | 3 | 3 | 0 | 0 | 1,27 s | [OK] |
| `migracoes/test_schema_migrations.py` | 9 | 9 | 0 | 0 | 3,35 s | [OK] |

### 3.3 Casos mais demorados

| # | Caso | Tempo |
| --- | --- | --- |
| 1 | `escolinha/test_integration_fluxo1_auth.py::test_integration_flow_auth` | 1,89 s |
| 2 | `escolinha/test_routers_coverage.py::test_alunos_coverage` | 1,69 s |
| 3 | `escolinha/test_routers_all.py::test_auth_routes` | 1,67 s |
| 4 | `escolinha/test_routers_coverage.py::test_matriculas_coverage` | 1,63 s |
| 5 | `escolinha/test_routers_coverage.py::test_auth_coverage` | 1,48 s |
| 6 | `escolinha/test_alunos_correcoes.py::test_upload_6mb_recusado` | 1,36 s |
| 7 | `escolinha/test_routers_coverage.py::test_turmas_coverage` | 1,33 s |
| 8 | `escolinha/test_routers_coverage.py::test_professores_coverage` | 1,30 s |
| 9 | `escolinha/test_auth_correcoes.py::test_gestao_de_usuarios_exclusiva_do_admin` | 1,27 s |
| 10 | `escolinha/test_routers_coverage.py::test_extra_routers_coverage` | 1,23 s |

## 4. Cobertura de código do backend

Medida com `pytest-cov` (coverage 7.18.0, cobertura de linhas) sobre o pacote `app/`.

| Indicador | Valor |
| --- | --- |
| Instruções | 6254 |
| Instruções executadas | 5963 |
| Instruções não executadas | 291 |
| **Cobertura total** | **95,3%** |

### 4.1 Por pacote

| Pacote | Instruções | Não executadas | Cobertura |
| --- | --- | --- | --- |
| `app` | 562 | 2 | 99,6% |
| `app/competicoes` | 121 | 0 | 100,0% |
| `app/competicoes/api` | 309 | 2 | 99,4% |
| `app/competicoes/contratos` | 716 | 1 | 99,9% |
| `app/competicoes/modelos` | 289 | 0 | 100,0% |
| `app/competicoes/servicos` | 2273 | 205 | 91,0% |
| `app/competicoes/servicos/motores` | 870 | 51 | 94,1% |
| `app/routers` | 689 | 27 | 96,1% |
| `app/services` | 425 | 3 | 99,3% |

### 4.2 Arquivos com cobertura abaixo de 90%

| Arquivo | Instruções | Não executadas | Cobertura |
| --- | --- | --- | --- |
| `app/routers/atletas.py` | 50 | 12 | 76,0% |
| `app/competicoes/servicos/sumula.py` | 268 | 34 | 87,3% |
| `app/competicoes/servicos/partidas.py` | 255 | 32 | 87,5% |
| `app/competicoes/servicos/classificacao.py` | 227 | 25 | 89,0% |
| `app/competicoes/servicos/disciplina.py` | 283 | 29 | 89,8% |
| `app/competicoes/servicos/organizacao.py` | 479 | 49 | 89,8% |

## 5. Resultados dos testes E2E do frontend (Playwright)

Navegador: Chromium (Desktop Chrome), 1 worker, backend e frontend isolados com banco SQLite próprio.

| Spec | Casos | Passou | Falhou | Pulado | Tempo | Status |
| --- | --- | --- | --- | --- | --- | --- |
| `classificacao.spec.ts` | 4 | 4 | 0 | 0 | 4,28 s | [OK] |
| `correcoes-alunos.spec.ts` | 5 | 5 | 0 | 0 | 9,46 s | [OK] |
| `correcoes-classificacao.spec.ts` | 7 | 7 | 0 | 0 | 12,65 s | [OK] |
| `correcoes-disciplina.spec.ts` | 1 | 1 | 0 | 0 | 3,27 s | [OK] |
| `correcoes-elencos.spec.ts` | 4 | 4 | 0 | 0 | 6,48 s | [OK] |
| `correcoes-escolinha.spec.ts` | 11 | 11 | 0 | 0 | 23,35 s | [OK] |
| `correcoes-eventos.spec.ts` | 3 | 3 | 0 | 0 | 6,29 s | [OK] |
| `correcoes-jogos.spec.ts` | 4 | 4 | 0 | 0 | 8,42 s | [OK] |
| `correcoes-portal.spec.ts` | 5 | 5 | 0 | 0 | 7,08 s | [OK] |
| `correcoes-shell.spec.ts` | 9 | 9 | 0 | 0 | 8,64 s | [OK] |
| `disciplina.spec.ts` | 4 | 4 | 0 | 0 | 7,29 s | [OK] |
| `elencos.spec.ts` | 6 | 6 | 0 | 0 | 8,23 s | [OK] |
| `estrutura.spec.ts` | 4 | 4 | 0 | 0 | 4,53 s | [OK] |
| `exclusao.spec.ts` | 1 | 1 | 0 | 0 | 2,94 s | [OK] |
| `jogos.spec.ts` | 2 | 2 | 0 | 0 | 4,31 s | [OK] |
| `organizacao.spec.ts` | 4 | 4 | 0 | 0 | 5,32 s | [OK] |
| `portal.spec.ts` | 6 | 6 | 0 | 0 | 17,05 s | [OK] |
| `sumula.spec.ts` | 3 | 3 | 0 | 0 | 3,92 s | [OK] |
| `tema.spec.ts` | 4 | 4 | 0 | 0 | 2,89 s | [OK] |
| `ui.spec.ts` | 13 | 13 | 0 | 0 | 9,02 s | [OK] |

## 6. Testes manuais (roteiros RT01–RT16)

Consolidação do último status registrado em cada roteiro de `Documents/testes/roteiros` (executados na versão V2.0.0 do frontend). Os defeitos abertos nesses roteiros foram corrigidos e revalidados no roteiro de regressão RT17 (seção 6.1).

| Roteiro | Data de execução | Casos | [OK] | [!] | [X] | [B] | Pendentes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RT01 – Alunos | 16/11/2026 | 13 | 7 | 3 | 3 | 0 | 0 |
| RT02 – Professores | 16/11/2026 | 13 | 10 | 2 | 1 | 0 | 0 |
| RT03 – Turmas | 16/11/2026 | 12 | 8 | 3 | 0 | 1 | 0 |
| RT04 – Modalidades | 16/11/2026 | 9 | 5 | 3 | 0 | 1 | 0 |
| RT05 – Matrículas | 16/11/2026 | 10 | 7 | 2 | 0 | 1 | 0 |
| RT06 – Usuários | 16/11/2026 | 10 | 7 | 2 | 0 | 1 | 0 |
| RT07 – Dashboard | 16/11/2026 | 7 | 3 | 4 | 0 | 0 | 0 |
| RT08 – Login e Estrutura | 16/11/2026 (casos 001–009 antes da pausa por limite de uso; 010–013 na retomada) | 13 | 9 | 3 | 1 | 0 | 0 |
| RT09 – Lista de competições | 16/11/2026 | 6 | 4 | 2 | 0 | 0 | 0 |
| RT10 – Competição e edição | 16/11/2026 | 9 | 5 | 4 | 0 | 0 | 0 |
| RT11 – Equipes e elencos | 16/11/2026 | 12 | 7 | 5 | 0 | 0 | 0 |
| RT12 – Jogos e súmula | 16/11/2026 (casos 001–004) e 23/11/2026 (casos 005–011) — **CONCLUÍDO** | 11 | 4 | 7 | 0 | 0 | 0 |
| RT13 – Classificação, desempates, decisão manual, chaveamento e ciclo de vida da edição | 23/11/2026 — **CONCLUÍDO** | 12 | 2 | 9 | 1 | 0 | 0 |
| RT14 – Disciplina: cartões, suspensões automáticas e manuais, cumprimento e revisão | 23/11/2026 — **CONCLUÍDO** | 10 | 5 | 5 | 0 | 0 | 0 |
| RT15 – Eventos: identidade, edições de evento e vínculo com competições | 23/11/2026 — **CONCLUÍDO** | 10 | 4 | 5 | 1 | 0 | 0 |
| RT16 – Portal público: publicação, acesso, conteúdo, privacidade e falhas | 23/11/2026 — **CONCLUÍDO** | 10 | 7 | 3 | 0 | 0 | 0 |
| **Total** |  | **167** | **94** | **62** | **7** | **4** | **0** |

Legenda: `[OK]` passou · `[!]` passou com ressalva · `[X]` falhou · `[B]` bloqueado · `[ ]` pendente.

### 6.1 Regressão das correções (RT17)

Roteiro RT17 (23/11/2026 — **CONCLUÍDO**): Todos os 76 defeitos (DF) e decisões de divergência (PD) dos roteiros RT01–RT16. 10 de 10 blocos de regressão com status `[OK]`. Detalhes em `roteiros/RT17-regressao-correcoes.md`.

## 7. Falhas, casos pulados e não executados

| Suíte | Caso | Resultado | Motivo |
| --- | --- | --- | --- |
| pytest | `tests/migracoes/test_harness_mysql.py::test_schema_equivale_orm_em_mysql` | Pulado | defina HARNESS_MYSQL_URL (servidor MySQL/TiDB sem nome de banco) |

## 8. Conclusão

Todas as suítes automatizadas executadas foram aprovadas: 695 casos passaram e nenhum falhou. A cobertura do backend ficou em 95,3%, acima da meta de 90% definida no plano. O caso pulado depende de um servidor MySQL real (`HARNESS_MYSQL_URL`) e é executado à parte, pelo script `scripts/testar_mysql_competicoes.py`, antes de publicar migrações. 

## Apêndice A — Casos do backend (pytest)

| Caso de teste | Resultado | Tempo |
| --- | --- | --- |
| `competicoes/test_agendamento_correcoes.py::test_agendar_dentro_do_periodo_ok` | Passou | 0,952 s |
| `competicoes/test_agendamento_correcoes.py::test_agendar_fora_do_periodo_422[corpo0]` | Passou | 0,248 s |
| `competicoes/test_agendamento_correcoes.py::test_agendar_fora_do_periodo_422[corpo1]` | Passou | 0,177 s |
| `competicoes/test_agendamento_correcoes.py::test_agendar_em_edicao_cancelada_409` | Passou | 0,191 s |
| `competicoes/test_agendamento_correcoes.py::test_agendar_jogo_finalizado_409` | Passou | 0,221 s |
| `competicoes/test_agendamento_correcoes.py::test_limpar_agendamento_de_jogo_agendado_ok` | Passou | 0,213 s |
| `competicoes/test_chaveamento_correcoes.py::test_vaga_posicao_grupo_tem_letra` | Passou | 0,376 s |
| `competicoes/test_chaveamento_correcoes.py::test_duelo_traz_placar_e_penaltis` | Passou | 0,427 s |
| `competicoes/test_chaveamento_correcoes.py::test_descricao_origem_sem_enum` | Passou | 0,565 s |
| `competicoes/test_chaveamento_correcoes.py::test_rotulos_de_fase` | Passou | 0,001 s |
| `competicoes/test_classificacao_correcoes.py::test_sem_jogos_nao_sinaliza_empate` | Passou | 0,208 s |
| `competicoes/test_classificacao_correcoes.py::test_decisao_traz_responsavel` | Passou | 0,314 s |
| `competicoes/test_classificacao_correcoes.py::test_decisao_invalidada_nao_revalida_ao_voltar_resultado` | Passou | 0,456 s |
| `competicoes/test_classificacao_correcoes.py::test_bloqueio_cita_a_posicao_em_disputa` | Passou | 0,323 s |
| `competicoes/test_classificacao_correcoes.py::test_bloqueio_pela_segunda_posicao` | Passou | 0,303 s |
| `competicoes/test_classificacao_correcoes.py::test_artilharia_empate_mesma_posicao` | Passou | 0,531 s |
| `competicoes/test_contratos_correcoes.py::test_numero_jogo_sequencial_grupos_e_mata_mata` | Passou | 0,603 s |
| `competicoes/test_contratos_correcoes.py::test_numero_jogo_estavel_apos_reabrir` | Passou | 0,649 s |
| `competicoes/test_contratos_correcoes.py::test_numero_jogo_no_portal_publico` | Passou | 0,583 s |
| `competicoes/test_contratos_correcoes.py::test_numerar_jogos_ordem_das_fases` | Passou | 0,001 s |
| `competicoes/test_contratos_correcoes.py::test_validacao_422_traz_detalhes_legiveis` | Passou | 0,030 s |
| `competicoes/test_contratos_correcoes.py::test_detail_com_codigo_fora_de_competicoes_vai_na_raiz` | Passou | 0,010 s |
| `competicoes/test_contratos_correcoes.py::test_partidas_trazem_sigla_das_equipes` | Passou | 0,699 s |
| `competicoes/test_contratos_infra.py::test_configuracao_aplica_defaults_de_pontuacao_e_disciplina` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_grupos_e_eliminatoria_aplicam_defaults` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[MATA_MATA-dados0-gol_fora_de_casa]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[MATA_MATA-dados1-disciplina.desconhecido]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[MATA_MATA-dados2-formato]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[GRUPOS-dados3-formato]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[PONTOS_CORRIDOS-dados4-quantidade_grupos]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[PONTOS_CORRIDOS-dados5-desempates]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[PONTOS_CORRIDOS-dados6-desempates]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[PONTOS_CORRIDOS-dados7-desempates.0]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[PONTOS_CORRIDOS-dados8-pontuacao.vitoria]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[PONTOS_CORRIDOS-dados9-pontuacao.empate]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[PONTOS_CORRIDOS-dados10-pontuacao.derrota]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[MATA_MATA-dados11-disciplina.limite_amarelos]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[MATA_MATA-dados12-disciplina.jogos_por_acumulo]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[MATA_MATA-dados13-disciplina.jogos_por_vermelho]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[MATA_MATA-dados14-disciplina.jogos_por_segundo_amarelo]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_configuracao_recusa_dados_invalidos_com_campos[GRUPOS_MATA_MATA-dados15-quantidade_grupos]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_defaults_nao_compartilham_estado_e_entrada_nao_e_mutada` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_contratos_criacao_aceitam_dados_tipados_e_exigem_revisao` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_contratos_elenco_recusam_campos_escolares_e_nao_exigem_camisa` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_revisao_rejeita_desatualizada_e_incrementa` | Passou | 0,010 s |
| `competicoes/test_contratos_infra.py::test_bloquear_edicao_sqlite_retorna_registro_e_recusa_inexistente` | Passou | 0,011 s |
| `competicoes/test_contratos_infra.py::test_bloqueio_mysql_emite_for_update_e_refresca_entidade` | Passou | 0,052 s |
| `competicoes/test_contratos_infra.py::test_transacao_faz_commit_ao_sair` | Passou | 0,018 s |
| `competicoes/test_contratos_infra.py::test_transacao_faz_rollback_em_excecao` | Passou | 0,009 s |
| `competicoes/test_contratos_infra.py::test_transacao_faz_rollback_se_commit_falhar` | Passou | 0,010 s |
| `competicoes/test_contratos_infra.py::test_auditoria_preserva_autor_e_snapshot_sem_commit_parcial` | Passou | 0,018 s |
| `competicoes/test_contratos_infra.py::test_tratadores_respondem_envelope[NaoEncontrado-404-NAO_ENCONTRADO]` | Passou | 0,006 s |
| `competicoes/test_contratos_infra.py::test_tratadores_respondem_envelope[ConflitoEstado-409-CONFLITO_ESTADO]` | Passou | 0,005 s |
| `competicoes/test_contratos_infra.py::test_tratadores_respondem_envelope[ConflitoRevisao-409-CONFLITO_REVISAO]` | Passou | 0,005 s |
| `competicoes/test_contratos_infra.py::test_tratadores_respondem_envelope[Duplicidade-409-DUPLICIDADE]` | Passou | 0,005 s |
| `competicoes/test_contratos_infra.py::test_tratadores_respondem_envelope[ConfiguracaoInvalida-422-CONFIGURACAO_INVALIDA]` | Passou | 0,005 s |
| `competicoes/test_contratos_infra.py::test_main_registra_tratadores_e_router_central_inclui_subrouters` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_validacao_http_responde_envelope_sem_expor_entrada[dados0-campos0]` | Passou | 0,005 s |
| `competicoes/test_contratos_infra.py::test_validacao_http_responde_envelope_sem_expor_entrada[dados1-campos1]` | Passou | 0,005 s |
| `competicoes/test_contratos_infra.py::test_envelope_de_validacao_limitado_ao_dominio_competicoes[/competicoes-True]` | Passou | 0,005 s |
| `competicoes/test_contratos_infra.py::test_envelope_de_validacao_limitado_ao_dominio_competicoes[/competicoes/competidores-True]` | Passou | 0,006 s |
| `competicoes/test_contratos_infra.py::test_envelope_de_validacao_limitado_ao_dominio_competicoes[/alunos/-False]` | Passou | 0,005 s |
| `competicoes/test_contratos_infra.py::test_envelope_de_validacao_limitado_ao_dominio_competicoes[/competicoes-outro-False]` | Passou | 0,008 s |
| `competicoes/test_contratos_infra.py::test_erros_de_seguranca_usam_envelope_apenas_em_competicoes[None-401-NAO_AUTENTICADO-/competicoes/recurso-True]` | Passou | 0,024 s |
| `competicoes/test_contratos_infra.py::test_erros_de_seguranca_usam_envelope_apenas_em_competicoes[None-401-NAO_AUTENTICADO-/alunos/-False]` | Passou | 0,024 s |
| `competicoes/test_contratos_infra.py::test_erros_de_seguranca_usam_envelope_apenas_em_competicoes[professor-403-ACESSO_NEGADO-/competicoes/recurso-True]` | Passou | 0,029 s |
| `competicoes/test_contratos_infra.py::test_erros_de_seguranca_usam_envelope_apenas_em_competicoes[professor-403-ACESSO_NEGADO-/alunos/-False]` | Passou | 0,028 s |
| `competicoes/test_contratos_infra.py::test_erros_de_seguranca_usam_envelope_apenas_em_competicoes[coordenador-200-None-/competicoes/recurso-True]` | Passou | 0,029 s |
| `competicoes/test_contratos_infra.py::test_erros_de_seguranca_usam_envelope_apenas_em_competicoes[coordenador-200-None-/alunos/-False]` | Passou | 0,027 s |
| `competicoes/test_contratos_infra.py::test_contratos_rejeitam_periodo_invertido[EdicaoEventoCriar-extras0]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_contratos_rejeitam_periodo_invertido[EdicaoCompeticaoCriar-extras1]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_contratos_rejeitam_periodo_invertido[EdicaoCompeticaoAtualizar-extras2]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_contratos_rejeitam_periodo_invertido[EdicaoEventoAtualizar-extras3]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_patch_aceita_data_parcial_ou_periodo_de_um_dia[dados0]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_patch_aceita_data_parcial_ou_periodo_de_um_dia[dados1]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_patch_aceita_data_parcial_ou_periodo_de_um_dia[dados2]` | Passou | 0,001 s |
| `competicoes/test_contratos_infra.py::test_fixtures_autenticam_por_papel_na_mesma_sessao_sqlite[None-401]` | Passou | 0,034 s |
| `competicoes/test_contratos_infra.py::test_fixtures_autenticam_por_papel_na_mesma_sessao_sqlite[admin-200]` | Passou | 0,042 s |
| `competicoes/test_contratos_infra.py::test_fixtures_autenticam_por_papel_na_mesma_sessao_sqlite[coordenador-200]` | Passou | 0,044 s |
| `competicoes/test_contratos_infra.py::test_fixtures_autenticam_por_papel_na_mesma_sessao_sqlite[professor-200]` | Passou | 0,041 s |
| `competicoes/test_contratos_infra.py::test_fixture_usuario_persiste_apos_rollback_de_operacao` | Passou | 0,020 s |
| `competicoes/test_disciplina_correcoes.py::test_remover_ocorrencia_de_partida_reaberta_exige_motivo` | Passou | 0,419 s |
| `competicoes/test_disciplina_correcoes.py::test_remover_ocorrencia_em_partida_nunca_finalizada_sem_motivo_ok` | Passou | 0,414 s |
| `competicoes/test_disciplina_correcoes.py::test_reprocessar_nao_cria_copia_cancelada` | Passou | 0,441 s |
| `competicoes/test_disciplina_correcoes.py::test_suspensao_cancelada_quando_o_cartao_e_removido` | Passou | 0,518 s |
| `competicoes/test_disciplina_correcoes.py::test_suspensao_traz_responsavel_e_historico` | Passou | 0,387 s |
| `competicoes/test_disciplina_correcoes.py::test_cumprimento_traz_responsavel` | Passou | 0,411 s |
| `competicoes/test_disciplina_correcoes.py::test_cumprida_sem_cumprimento_422` | Passou | 0,378 s |
| `competicoes/test_disciplina_correcoes.py::test_partidas_elegiveis_filtra_origem_outra_equipe_agendada_e_jogada` | Passou | 0,505 s |
| `competicoes/test_disciplina_correcoes.py::test_partidas_elegiveis_suspensao_inexistente_404` | Passou | 0,045 s |
| `competicoes/test_disciplina_correcoes.py::test_acumulo_cancelado_quando_amarelo_anterior_e_removido` | Passou | 0,556 s |
| `competicoes/test_disciplina_correcoes.py::test_acumulo_reaproveitado_ao_reabrir_jogo_anterior_sem_mudar_cartoes` | Passou | 0,357 s |
| `competicoes/test_e2e_fatia1.py::test_ciclo_completo_da_fatia_1` | Passou | 0,229 s |
| `competicoes/test_e2e_fatia1.py::test_duas_edicoes_nao_misturam_inscricoes` | Passou | 0,131 s |
| `competicoes/test_e2e_fatia1.py::test_nenhum_consumidor_das_rotas_retiradas` | Passou | 0,022 s |
| `competicoes/test_e2e_fatia1.py::test_regressao_de_escolinhas_apos_consolidacao` | Passou | 0,332 s |
| `competicoes/test_e2e_fatia2.py::test_fluxo_completo_pontos_corridos` | Passou | 0,337 s |
| `competicoes/test_e2e_fatia2.py::test_fluxo_completo_grupos_mata_mata_com_avanco` | Passou | 0,388 s |
| `competicoes/test_e2e_fatia2.py::test_desfazer_tabela_e_guardas` | Passou | 0,276 s |
| `competicoes/test_e2e_fatia3.py::test_fluxo_completo_fatia3_sumula_disciplina_artilharia` | Passou | 0,750 s |
| `competicoes/test_e2e_fatia3.py::test_fluxo_completo_fatia3_mata_mata_e_reabertura_travada` | Passou | 0,515 s |
| `competicoes/test_e2e_fatia3.py::test_fluxo_completo_fatia3_grupos_desempate_manual_e_ciclo_vida` | Passou | 0,690 s |
| `competicoes/test_elencos.py::test_terceiro_sem_aluno_e_cadastrado` | Passou | 0,026 s |
| `competicoes/test_elencos.py::test_importar_aluno_duas_vezes_devolve_o_mesmo_competidor` | Passou | 0,036 s |
| `competicoes/test_elencos.py::test_importacoes_concorrentes_do_mesmo_aluno_nao_duplicam` | Passou | 0,042 s |
| `competicoes/test_elencos.py::test_importacoes_concorrentes_threads` | Passou | 0,062 s |
| `competicoes/test_elencos.py::test_excluir_aluno_preserva_competidor_e_elenco_historico` | Passou | 0,074 s |
| `competicoes/test_elencos.py::test_importar_nao_traz_dados_escolares` | Passou | 0,031 s |
| `competicoes/test_elencos.py::test_importar_aluno_inexistente_levanta_nao_encontrado` | Passou | 0,014 s |
| `competicoes/test_elencos.py::test_competidor_em_duas_equipes_da_mesma_edicao_e_conflito` | Passou | 0,055 s |
| `competicoes/test_elencos.py::test_mesmo_competidor_em_edicoes_diferentes_e_permitido` | Passou | 0,072 s |
| `competicoes/test_elencos.py::test_camisa_repetida_e_aceita` | Passou | 0,063 s |
| `competicoes/test_elencos.py::test_alterar_nome_do_competidor_nao_reescreve_nome_esportivo` | Passou | 0,051 s |
| `competicoes/test_elencos.py::test_inscrever_em_equipe_de_outra_edicao_e_rejeitado` | Passou | 0,038 s |
| `competicoes/test_elencos.py::test_copiar_equipes_cria_inscricoes_novas_reusando_competidores` | Passou | 0,090 s |
| `competicoes/test_elencos.py::test_copiar_equipes_exige_destino_em_rascunho` | Passou | 0,027 s |
| `competicoes/test_elencos.py::test_copiar_equipes_e_atomico` | Passou | 0,056 s |
| `competicoes/test_elencos.py::test_equipe_pode_ser_criada_vazia_em_rascunho` | Passou | 0,044 s |
| `competicoes/test_elencos.py::test_nome_equipe_duplicado_na_mesma_edicao_rejeitado` | Passou | 0,050 s |
| `competicoes/test_elencos.py::test_inativar_integrante_preserva_registro` | Passou | 0,057 s |
| `competicoes/test_elencos.py::test_listar_competidores_busca_e_paginacao` | Passou | 0,040 s |
| `competicoes/test_elencos.py::test_listar_equipes` | Passou | 0,210 s |
| `competicoes/test_elencos.py::test_operacoes_de_escrita_gravam_auditoria` | Passou | 0,055 s |
| `competicoes/test_elencos.py::test_permissao_de_escrita_por_papel[None-401]` | Passou | 0,027 s |
| `competicoes/test_elencos.py::test_permissao_de_escrita_por_papel[professor-403]` | Passou | 0,027 s |
| `competicoes/test_elencos.py::test_permissao_de_escrita_por_papel[coordenador-201]` | Passou | 0,033 s |
| `competicoes/test_elencos.py::test_endpoints_api_completos` | Passou | 0,167 s |
| `competicoes/test_elencos_correcoes.py::test_copia_ignora_integrante_inativo` | Passou | 0,165 s |
| `competicoes/test_elencos_correcoes.py::test_patch_integrante_camisa_posicao_e_nome_esportivo` | Passou | 0,176 s |
| `competicoes/test_elencos_correcoes.py::test_patch_integrante_recusa_nome_esportivo_vazio` | Passou | 0,136 s |
| `competicoes/test_elencos_correcoes.py::test_patch_equipe_nome_e_sigla` | Passou | 0,147 s |
| `competicoes/test_elencos_correcoes.py::test_patch_equipe_permitido_com_edicao_em_andamento` | Passou | 0,205 s |
| `competicoes/test_elencos_correcoes.py::test_sigla_duplicada_409` | Passou | 0,164 s |
| `competicoes/test_elencos_correcoes.py::test_nome_de_equipe_duplicado_no_patch_409` | Passou | 0,147 s |
| `competicoes/test_elencos_correcoes.py::test_origens_de_copia_listam_edicoes_da_competicao_menos_a_atual` | Passou | 0,149 s |
| `competicoes/test_elencos_correcoes.py::test_origens_de_copia_edicao_inexistente_404` | Passou | 0,031 s |
| `competicoes/test_eventos_correcoes.py::test_excluir_evento_apaga_toda_a_arvore` | Passou | 0,393 s |
| `competicoes/test_eventos_correcoes.py::test_excluir_evento_preserva_competicao_com_outra_edicao` | Passou | 0,389 s |
| `competicoes/test_eventos_correcoes.py::test_excluir_evento_exige_nome_exato` | Passou | 0,221 s |
| `competicoes/test_eventos_correcoes.py::test_excluir_evento_exige_coordenador` | Passou | 0,052 s |
| `competicoes/test_eventos_correcoes.py::test_excluir_edicao_de_evento_em_cascata` | Passou | 0,407 s |
| `competicoes/test_eventos_correcoes.py::test_previa_exclusao_conta_impacto` | Passou | 0,349 s |
| `competicoes/test_eventos_correcoes.py::test_nome_de_evento_duplicado_recusado_ignorando_caixa_e_acento` | Passou | 0,051 s |
| `competicoes/test_eventos_correcoes.py::test_nome_de_competicao_duplicado_recusado` | Passou | 0,055 s |
| `competicoes/test_eventos_correcoes.py::test_renomear_evento_para_nome_existente_recusado` | Passou | 0,079 s |
| `competicoes/test_eventos_correcoes.py::test_renomear_competicao_para_nome_existente_recusado` | Passou | 0,071 s |
| `competicoes/test_eventos_correcoes.py::test_patch_evento_descricao_null_apaga` | Passou | 0,059 s |
| `competicoes/test_eventos_correcoes.py::test_patch_competicao_descricao_null_apaga` | Passou | 0,079 s |
| `competicoes/test_eventos_correcoes.py::test_edicao_evento_lista_competicoes_vinculadas` | Passou | 0,372 s |
| `competicoes/test_eventos_correcoes.py::test_vincular_edicao_existente_dentro_do_periodo` | Passou | 0,125 s |
| `competicoes/test_eventos_correcoes.py::test_vincular_edicao_fora_do_periodo_422` | Passou | 0,085 s |
| `competicoes/test_eventos_correcoes.py::test_vincular_edicao_ja_vinculada_409` | Passou | 0,923 s |
| `competicoes/test_eventos_correcoes.py::test_edicao_de_competicao_informa_o_evento` | Passou | 0,546 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirEdicao::test_edicao_em_andamento_apaga_tudo_em_cascata` | Passou | 0,339 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirEdicao::test_mata_mata_apaga_duelos_e_vagas` | Passou | 0,126 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirEdicao::test_edicao_inexistente_e_404` | Passou | 0,018 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirEdicao::test_api_exclui_edicao_com_tabela` | Passou | 0,249 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirEquipe::test_equipe_apaga_seus_atletas_e_preserva_competidores` | Passou | 0,059 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirEquipe::test_equipe_com_tabela_gerada_e_conflito` | Passou | 0,065 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirEquipe::test_api_exclui_equipe` | Passou | 0,094 s |
| `competicoes/test_exclusao_cascata.py::TestCompatibilidadeMySQL::test_excluir_edicao_e_equipe_sem_subconsulta_em_delete` | Passou | 0,229 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirCompeticao::test_competicao_apaga_todas_as_edicoes_e_preserva_as_outras` | Passou | 0,344 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirCompeticao::test_competicao_inexistente_e_404` | Passou | 0,016 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirCompeticao::test_api_exclui_competicao` | Passou | 0,234 s |
| `competicoes/test_exclusao_cascata.py::TestExcluirCompeticao::test_sem_subconsulta_em_delete` | Passou | 0,218 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[__init__.py]` | Passou | 0,002 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[api/__init__.py]` | Passou | 0,002 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[api/classificacao.py]` | Passou | 0,002 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[api/disciplina.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[api/disputa.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[api/elencos.py]` | Passou | 0,005 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[api/organizacao.py]` | Passou | 0,214 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[api/partidas.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[api/publico.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[api/sumula.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/__init__.py]` | Passou | 0,001 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/classificacao.py]` | Passou | 0,002 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/comuns.py]` | Passou | 0,002 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/configuracao.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/disciplina.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/disputa.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/elencos.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/organizacao.py]` | Passou | 0,004 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/partidas.py]` | Passou | 0,002 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/publico.py]` | Passou | 0,004 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[contratos/sumula.py]` | Passou | 0,002 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[erros.py]` | Passou | 0,004 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[infra.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[modelos/__init__.py]` | Passou | 0,001 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[modelos/disciplina.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[modelos/disputa.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[modelos/operacao.py]` | Passou | 0,002 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[modelos/organizacao.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[modelos/partidas.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[modelos/pessoas.py]` | Passou | 0,003 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/__init__.py]` | Passou | 0,001 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/chave.py]` | Passou | 0,004 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/classificacao.py]` | Passou | 0,012 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/disciplina.py]` | Passou | 0,017 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/disputa.py]` | Passou | 0,014 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/elencos.py]` | Passou | 0,012 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/exclusao.py]` | Passou | 0,004 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/motores/__init__.py]` | Passou | 0,001 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/motores/avanco.py]` | Passou | 0,005 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/motores/chaveamento.py]` | Passou | 0,008 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/motores/classificacao.py]` | Passou | 0,009 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/motores/disciplina.py]` | Passou | 0,009 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/motores/sumula.py]` | Passou | 0,008 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/numeracao.py]` | Passou | 0,002 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/organizacao.py]` | Passou | 0,022 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/partidas.py]` | Passou | 0,012 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/publico.py]` | Passou | 0,008 s |
| `competicoes/test_mensagens_acentuadas.py::test_mensagens_com_acentuacao[servicos/sumula.py]` | Passou | 0,012 s |
| `competicoes/test_mensagens_acentuadas.py::test_detector_reconhece_texto_sem_acento` | Passou | 0,002 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_com_folga_imediata` | Passou | 0,001 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_jogo_unico_tempo_normal` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_jogo_unico_penaltis` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_jogo_unico_empate_sem_penaltis` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_ida_e_volta_agregado_direto` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_ida_e_volta_empate_agregado_penaltis` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_ida_e_volta_uma_partida_pendente` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_propagar_avanco_grafo_vencedor_e_terceiro_lugar` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_com_folga_posicao_1` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_sem_partidas_nem_folga` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_resolver_duelo_ida_e_volta_mandante_ida_vence` | Passou | 0,000 s |
| `competicoes/test_motor_avanco.py::test_propagar_avanco_grafo_sem_perdedor` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestContratosDisputa::test_grupo_criar` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestContratosDisputa::test_grupo_detalhe` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestContratosDisputa::test_distribuicao_grupos_entrada` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestContratosDisputa::test_vaga_duelo_detalhe` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestContratosDisputa::test_duelo_detalhe` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestContratosDisputa::test_tabela_gerada_resultado` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestMotorPontosCorridos::test_validacao_minimo_equipes` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestMotorPontosCorridos::test_liga_par_4_equipes_turno_unico` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestMotorPontosCorridos::test_liga_impar_5_equipes_com_folgas_reais` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestMotorPontosCorridos::test_turno_e_returno_inversao_estrita_mandos` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestDistribuicaoETabelaGrupos::test_validacao_distribuicao_minimo_equipes` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestDistribuicaoETabelaGrupos::test_distribuicao_8_equipes_em_2_grupos` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestDistribuicaoETabelaGrupos::test_gerar_tabela_grupos_agrupa_por_rodada` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestMotorMataMata::test_validacao_minimo_equipes_mata_mata` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestMotorMataMata::test_arvore_potencia_de_2_8_equipes` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestMotorMataMata::test_arvore_nao_potencia_de_2_6_equipes_com_folgas` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestMotorMataMata::test_terceiro_lugar_com_semifinais` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestMotorMataMata::test_terceiro_lugar_ignorado_quando_nao_ha_semifinais` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestCruzamentoGruposMataMata::test_cruzamento_2_grupos_2_classificados` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestCruzamentoGruposMataMata::test_cruzamento_4_grupos_2_classificados` | Passou | 0,001 s |
| `competicoes/test_motor_chaveamento.py::TestCruzamentoGruposMataMata::test_cruzamento_com_terceiro_lugar` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestCruzamentoGruposMataMata::test_cruzamento_validacoes_erro` | Passou | 0,002 s |
| `competicoes/test_motor_chaveamento.py::TestCasosDeBorda::test_liga_minima_2_equipes` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestCasosDeBorda::test_liga_3_equipes_impar` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestCasosDeBorda::test_mata_mata_ida_volta_propaga_flag` | Passou | 0,000 s |
| `competicoes/test_motor_chaveamento.py::TestCasosDeBorda::test_mata_mata_7_equipes_uma_folga` | Passou | 0,001 s |
| `competicoes/test_motor_classificacao.py::test_classificacao_pontos_corridos_quatro_equipes` | Passou | 0,001 s |
| `competicoes/test_motor_classificacao.py::test_desempate_por_vitorias_saldo_e_gols_pro` | Passou | 0,000 s |
| `competicoes/test_motor_classificacao.py::test_desempate_confronto_direto_duas_equipes` | Passou | 0,001 s |
| `competicoes/test_motor_classificacao.py::test_desempate_confronto_direto_mini_tabela_tres_equipes` | Passou | 0,001 s |
| `competicoes/test_motor_classificacao.py::test_confronto_direto_ignorado_se_jogos_mutuos_nao_finalizados` | Passou | 0,000 s |
| `competicoes/test_motor_classificacao.py::test_empate_persistente_sem_desempate_por_id` | Passou | 0,001 s |
| `competicoes/test_motor_classificacao.py::test_aproveitamento_pontos_customizados` | Passou | 0,000 s |
| `competicoes/test_motor_classificacao.py::test_ignora_partidas_nao_finalizadas` | Passou | 0,000 s |
| `competicoes/test_motor_classificacao.py::test_contratos_tabela_e_detalhe` | Passou | 0,014 s |
| `competicoes/test_motor_classificacao.py::test_classificacao_tabela_vazia` | Passou | 0,000 s |
| `competicoes/test_motor_classificacao.py::test_classificacao_sem_jogos_todas_empatadas` | Passou | 0,001 s |
| `competicoes/test_motor_classificacao.py::test_suporte_ocorrencias_gol` | Passou | 0,000 s |
| `competicoes/test_motor_disciplina.py::test_criterios_desempate_disciplinares_na_configuracao` | Passou | 0,000 s |
| `competicoes/test_motor_disciplina.py::test_contratos_disciplina_validacao_estrita` | Passou | 0,001 s |
| `competicoes/test_motor_disciplina.py::test_segundo_amarelo_nao_conta_para_acumulo_de_amarelos` | Passou | 0,001 s |
| `competicoes/test_motor_disciplina.py::test_zeragem_amarelos_ao_encerrar_grupos_preserva_suspensoes_anteriores` | Passou | 0,001 s |
| `competicoes/test_motor_disciplina.py::test_reconciliar_suspensoes_idempotencia_e_protecao_em_revisao` | Passou | 0,000 s |
| `competicoes/test_motor_disciplina.py::test_validar_elegibilidade_cumprimento_regras` | Passou | 0,002 s |
| `competicoes/test_motor_disciplina.py::test_calcular_hash_resultados_determinismo_e_invalidacao` | Passou | 0,000 s |
| `competicoes/test_motor_disciplina.py::test_classificacao_desempate_cartoes_e_decisao_manual` | Passou | 0,001 s |
| `competicoes/test_motor_disciplina.py::test_partidas_canceladas_e_em_andamento_e_cartoes_por_equipe` | Passou | 0,001 s |
| `competicoes/test_motor_sumula.py::test_contratos_sumula_validacao_basica` | Passou | 0,001 s |
| `competicoes/test_motor_sumula.py::test_resolver_equipe_beneficiada_gol_sem_autor` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_resolver_equipe_beneficiada_gol_com_autor_valido` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_resolver_equipe_beneficiada_gol_autor_equipe_divergente_rejeitado` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_resolver_equipe_beneficiada_gol_contra_inverte_para_adversario` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_resolver_equipe_beneficiada_cartoes_e_gol_contra_exigem_integrante` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_resolver_equipe_beneficiada_cartoes_retornam_equipe_do_integrante` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_resolver_equipe_beneficiada_rejeita_equipe_ou_integrante_fora_da_partida` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_avaliar_derivacao_segundo_amarelo_fluxo_completo` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_validar_ajuste_resultado_simples_protege_gols_identificados_e_contra` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_calcular_artilharia_ignora_gol_contra_sem_autor_e_canceladas` | Passou | 0,001 s |
| `competicoes/test_motor_sumula.py::test_analisar_impacto_reabertura_semifinal_desfaz_final_e_terceiro_agendados` | Passou | 0,001 s |
| `competicoes/test_motor_sumula.py::test_analisar_impacto_reabertura_bloqueia_se_terceiro_lugar_ja_iniciou` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_analisar_impacto_reabertura_ida_volta_bloqueia_se_volta_iniciou` | Passou | 0,000 s |
| `competicoes/test_motor_sumula.py::test_analisar_impacto_reabertura_partida_grupo_e_reabrir_grupos` | Passou | 0,001 s |
| `competicoes/test_motor_sumula.py::test_analisar_impacto_reabertura_transitivo_multinivel_quartas_ate_final_e_terceiro` | Passou | 0,001 s |
| `competicoes/test_organizacao.py::test_criar_evento_cria_identidade_e_primeira_edicao` | Passou | 0,030 s |
| `competicoes/test_organizacao.py::test_slug_unico_gera_sufixo_se_necessario` | Passou | 0,033 s |
| `competicoes/test_organizacao.py::test_obter_evento_e_nao_encontrado` | Passou | 0,035 s |
| `competicoes/test_organizacao.py::test_listar_eventos_com_filtros_e_paginacao` | Passou | 0,029 s |
| `competicoes/test_organizacao.py::test_atualizar_evento_e_arquivar` | Passou | 0,045 s |
| `competicoes/test_organizacao.py::test_criar_edicao_evento_sucesso` | Passou | 0,041 s |
| `competicoes/test_organizacao.py::test_identificacao_repetida_no_mesmo_evento_e_duplicidade` | Passou | 0,036 s |
| `competicoes/test_organizacao.py::test_identificacao_igual_em_eventos_diferentes_e_permitida` | Passou | 0,043 s |
| `competicoes/test_organizacao.py::test_encurtar_periodo_do_evento_que_nao_cabe_nos_filhos_falha_sem_alterar` | Passou | 0,031 s |
| `competicoes/test_organizacao.py::test_excluir_evento_com_edicoes_em_cascata` | Passou | 0,040 s |
| `competicoes/test_organizacao.py::test_competicao_pode_existir_sem_evento` | Passou | 0,028 s |
| `competicoes/test_organizacao.py::test_identificacao_repetida_na_mesma_competicao_e_conflito` | Passou | 0,031 s |
| `competicoes/test_organizacao.py::test_identificacao_igual_em_competicoes_diferentes_e_permitida` | Passou | 0,035 s |
| `competicoes/test_organizacao.py::test_datas_invertidas_sao_rejeitadas` | Passou | 0,018 s |
| `competicoes/test_organizacao.py::test_edicao_esportiva_deve_caber_no_periodo_do_evento` | Passou | 0,028 s |
| `competicoes/test_organizacao.py::test_revisao_desatualizada_retorna_conflito_mesmo_com_payload_identico` | Passou | 0,028 s |
| `competicoes/test_organizacao.py::test_atualizacao_bem_sucedida_incrementa_revisao` | Passou | 0,034 s |
| `competicoes/test_organizacao.py::test_trocar_modalidade_de_competicao_com_edicoes_e_conflito` | Passou | 0,040 s |
| `competicoes/test_organizacao.py::test_publicar_rascunho_e_despublicar_finalizada` | Passou | 0,042 s |
| `competicoes/test_organizacao.py::test_excluir_edicao_em_qualquer_estado` | Passou | 0,054 s |
| `competicoes/test_organizacao.py::test_operacoes_de_escrita_sao_auditadas` | Passou | 0,034 s |
| `competicoes/test_organizacao.py::test_permissao_de_escrita_por_papel[None-401]` | Passou | 0,026 s |
| `competicoes/test_organizacao.py::test_permissao_de_escrita_por_papel[professor-403]` | Passou | 0,028 s |
| `competicoes/test_organizacao.py::test_permissao_de_escrita_por_papel[coordenador-201]` | Passou | 0,039 s |
| `competicoes/test_organizacao.py::test_fluxo_http_completo_evento_e_edicao` | Passou | 0,098 s |
| `competicoes/test_organizacao.py::test_fluxo_http_completo_competicao_e_edicao` | Passou | 0,156 s |
| `competicoes/test_organizacao.py::test_obter_competicao_e_edicao_nao_encontrado` | Passou | 0,008 s |
| `competicoes/test_organizacao.py::test_criar_competicao_com_modalidade_inexistente_falha` | Passou | 0,020 s |
| `competicoes/test_organizacao.py::test_atualizar_edicao_evento_duplicidade` | Passou | 0,036 s |
| `competicoes/test_organizacao.py::test_atualizar_edicao_competicao_duplicidade` | Passou | 0,027 s |
| `competicoes/test_organizacao.py::test_excluir_evento_sem_edicoes_sucesso` | Passou | 0,035 s |
| `competicoes/test_preservacao.py::test_revisao_encadeada_no_baseline` | Passou | 0,003 s |
| `competicoes/test_preservacao.py::test_revisao_nao_importa_modelos` | Passou | 0,002 s |
| `competicoes/test_preservacao.py::test_upgrade_exige_descarte_explicito` | Passou | 0,308 s |
| `competicoes/test_preservacao.py::test_upgrade_recusa_opcao_com_valor_diferente_de_sim` | Passou | 0,302 s |
| `competicoes/test_preservacao.py::test_upgrade_aceita_opcao_por_x_argument` | Passou | 0,536 s |
| `competicoes/test_preservacao.py::test_upgrade_preserva_dados_de_escolinhas` | Passou | 0,582 s |
| `competicoes/test_preservacao.py::test_upgrade_de_snapshot_e_de_banco_vazio_chegam_ao_mesmo_schema` | Passou | 0,630 s |
| `competicoes/test_preservacao.py::test_downgrade_da_consolidacao_falha_sem_mutar` | Passou | 0,189 s |
| `competicoes/test_preservacao.py::test_importar_main_nao_cria_tabelas` | Passou | 0,978 s |
| `competicoes/test_preservacao.py::test_codigo_esportivo_antigo_removido` | Passou | 0,001 s |
| `competicoes/test_preservacao.py::test_main_nao_expoe_rotas_esportivas_antigas` | Passou | 0,001 s |
| `competicoes/test_preservacao.py::test_rota_de_atleta_em_equipe_responde_410` | Passou | 0,005 s |
| `competicoes/test_preservacao.py::test_mappers_carregam` | Passou | 0,001 s |
| `competicoes/test_preservacao.py::test_modelos_reexportados` | Passou | 0,000 s |
| `competicoes/test_publico_allowlist.py::test_cada_schema_publico_tem_exatamente_os_campos_decididos` | Passou | 0,001 s |
| `competicoes/test_publico_allowlist.py::test_todo_schema_do_modulo_esta_na_allowlist` | Passou | 0,001 s |
| `competicoes/test_publico_allowlist.py::test_nenhum_campo_proibido` | Passou | 0,001 s |
| `competicoes/test_publico_allowlist.py::test_integrante_publico_so_tem_nome_camisa_posicao` | Passou | 0,000 s |
| `competicoes/test_publico_api.py::TestPublicacaoEVisibilidade::test_edicao_nao_publicada_e_inexistente_retornam_mesmo_404` | Passou | 0,036 s |
| `competicoes/test_publico_api.py::TestPublicacaoEVisibilidade::test_rascunho_publicado_aparece_e_cancelada_despublicada_some` | Passou | 0,238 s |
| `competicoes/test_publico_api.py::TestPublicacaoEVisibilidade::test_competicao_sem_edicao_publicada_nao_aparece` | Passou | 0,034 s |
| `competicoes/test_publico_api.py::TestPublicacaoEVisibilidade::test_evento_mostra_so_edicoes_com_disputa_publicada` | Passou | 0,070 s |
| `competicoes/test_publico_api.py::TestPublicacaoEVisibilidade::test_evento_sem_disputa_publicada_e_404` | Passou | 0,044 s |
| `competicoes/test_publico_api.py::TestPublicacaoEVisibilidade::test_competicao_arquivada_sai_da_lista_mas_edicao_continua_acessivel` | Passou | 0,048 s |
| `competicoes/test_publico_api.py::TestElencoEHistorico::test_elenco_publico_nao_vaza_dados_privados` | Passou | 0,055 s |
| `competicoes/test_publico_api.py::TestElencoEHistorico::test_historico_duas_edicoes_nao_se_misturam` | Passou | 0,061 s |
| `competicoes/test_publico_api.py::TestDisputaPublica::test_partidas_publicas_sem_placar_quando_agendadas` | Passou | 0,132 s |
| `competicoes/test_publico_api.py::TestDisputaPublica::test_classificacao_publica_espelha_a_administrativa` | Passou | 0,127 s |
| `competicoes/test_publico_api.py::TestDisputaPublica::test_chaveamento_publico_descreve_vagas_pendentes` | Passou | 0,098 s |
| `competicoes/test_publico_api.py::TestDisputaPublica::test_artilharia_publica_sem_ids_internos` | Passou | 0,146 s |
| `competicoes/test_publico_api.py::TestDisputaPublica::test_subrecursos_de_edicao_nao_publicada_retornam_404` | Passou | 0,046 s |
| `competicoes/test_revisao_estabilidade.py::TestChaveComFolgas::test_duelo_com_dois_vencedores_por_folga_recebe_partida` | Passou | 0,095 s |
| `competicoes/test_revisao_estabilidade.py::TestFinalUnica::test_final_unica_tem_um_jogo_em_chave_de_ida_e_volta` | Passou | 0,234 s |
| `competicoes/test_revisao_estabilidade.py::TestResultadoSimplesRespeitaTravas::test_partida_finalizada_nao_aceita_novo_resultado_simples` | Passou | 0,140 s |
| `competicoes/test_revisao_estabilidade.py::TestResultadoSimplesRespeitaTravas::test_partida_cancelada_nao_aceita_resultado_simples` | Passou | 0,100 s |
| `competicoes/test_revisao_estabilidade.py::TestResultadoSimplesRespeitaTravas::test_empate_eliminatorio_sem_penaltis_e_recusado` | Passou | 0,120 s |
| `competicoes/test_revisao_estabilidade.py::TestResultadoSimplesRespeitaTravas::test_penaltis_em_jogo_de_liga_sao_recusados` | Passou | 0,082 s |
| `competicoes/test_revisao_estabilidade.py::TestGeracaoValidaCombinacoes::test_cruzamento_nao_suportado_vira_422` | Passou | 0,052 s |
| `competicoes/test_revisao_estabilidade.py::TestGeracaoValidaCombinacoes::test_classificados_maior_que_o_grupo_vira_422` | Passou | 0,049 s |
| `competicoes/test_revisao_estabilidade.py::TestGeracaoValidaCombinacoes::test_distribuicao_manual_com_equipe_estranha_vira_422` | Passou | 0,051 s |
| `competicoes/test_revisao_estabilidade.py::TestOrganizacao::test_excluir_rascunho_com_equipes_apaga_equipes` | Passou | 0,055 s |
| `competicoes/test_revisao_estabilidade.py::TestOrganizacao::test_edicao_cancelada_pode_ser_despublicada` | Passou | 0,061 s |
| `competicoes/test_revisao_estabilidade.py::TestRevisaoDisciplinarPersiste::test_revisao_resolvida_nao_volta_a_em_revisao_ao_finalizar_outro_jogo` | Passou | 0,543 s |
| `competicoes/test_schema.py::test_tabelas_novas_existem` | Passou | 0,004 s |
| `competicoes/test_schema.py::test_tabelas_antigas_removidas` | Passou | 0,005 s |
| `competicoes/test_schema.py::test_tabelas_homonimas_tem_schema_novo` | Passou | 0,004 s |
| `competicoes/test_schema.py::test_tabelas_de_escolinhas_preservadas` | Passou | 0,003 s |
| `competicoes/test_schema.py::test_fk_do_sqlite_esta_ligada` | Passou | 0,004 s |
| `competicoes/test_schema.py::test_fk_impede_integrante_de_equipe_de_outra_edicao` | Passou | 0,021 s |
| `competicoes/test_schema.py::test_competidor_em_duas_equipes_da_mesma_edicao_e_rejeitado` | Passou | 0,019 s |
| `competicoes/test_schema.py::test_competidor_em_edicoes_diferentes_e_permitido` | Passou | 0,018 s |
| `competicoes/test_schema.py::test_camisa_repetida_na_mesma_equipe_e_permitida` | Passou | 0,015 s |
| `competicoes/test_schema.py::test_excluir_aluno_anula_origem_e_preserva_competidor` | Passou | 0,039 s |
| `competicoes/test_schema.py::test_aluno_importado_uma_unica_vez` | Passou | 0,010 s |
| `competicoes/test_schema.py::test_identificacao_de_edicao_e_unica_por_competicao_nao_global` | Passou | 0,011 s |
| `competicoes/test_schema.py::test_identificacao_de_edicao_de_evento_e_unica_por_evento` | Passou | 0,011 s |
| `competicoes/test_schema.py::test_nome_de_equipe_unico_por_edicao` | Passou | 0,014 s |
| `competicoes/test_schema.py::test_check_de_periodo_ordenado[criar_edicao_competicao]` | Passou | 0,011 s |
| `competicoes/test_schema.py::test_check_de_periodo_ordenado[criar_edicao_evento]` | Passou | 0,008 s |
| `competicoes/test_schema.py::test_defaults_do_banco` | Passou | 0,033 s |
| `competicoes/test_schema.py::test_edicao_de_competicao_sem_evento_e_permitida` | Passou | 0,010 s |
| `competicoes/test_schema.py::test_modalidade_competicoes_aponta_para_identidade_nova` | Passou | 0,010 s |
| `competicoes/test_schema.py::test_auditoria_preserva_autor_legivel_se_conta_sumir` | Passou | 0,023 s |
| `competicoes/test_schema.py::test_requisicao_partida_chave_unica_por_partida` | Passou | 0,023 s |
| `competicoes/test_schema_fatia2.py::test_tabelas_fatia2_registradas_no_metadata` | Passou | 0,004 s |
| `competicoes/test_schema_fatia2.py::test_colunas_obrigatorias_fatia2` | Passou | 0,005 s |
| `competicoes/test_schema_fatia2.py::test_coluna_id_grupo_em_equipes` | Passou | 0,004 s |
| `competicoes/test_schema_fatia2.py::test_fk_requisicao_partida` | Passou | 0,018 s |
| `competicoes/test_schema_fatia2.py::test_fk_composta_equipe_grupo_mesma_edicao` | Passou | 0,016 s |
| `competicoes/test_schema_fatia2.py::test_fk_composta_partida_equipes_mesma_edicao` | Passou | 0,018 s |
| `competicoes/test_schema_fatia2.py::test_fk_composta_partida_grupo_mesma_edicao` | Passou | 0,018 s |
| `competicoes/test_schema_fatia2.py::test_fk_composta_partida_duelo_mesma_edicao` | Passou | 0,019 s |
| `competicoes/test_schema_fatia2.py::test_check_partida_mandante_diferente_de_visitante` | Passou | 0,014 s |
| `competicoes/test_schema_fatia2.py::test_unicidade_grupos` | Passou | 0,013 s |
| `competicoes/test_schema_fatia2.py::test_unicidade_duelos` | Passou | 0,013 s |
| `competicoes/test_schema_fatia2.py::test_unicidade_vagas_duelo` | Passou | 0,014 s |
| `competicoes/test_schema_fatia2.py::test_cascade_delete_edicao_remove_grupos_e_duelos` | Passou | 0,037 s |
| `competicoes/test_schema_fatia2.py::test_cascade_delete_duelo_remove_vagas` | Passou | 0,034 s |
| `competicoes/test_schema_fatia2.py::test_cascade_delete_partida_remove_ocorrencias_e_requisicoes` | Passou | 0,041 s |
| `competicoes/test_schema_fatia3.py::test_tabelas_fatia3_registradas_no_metadata` | Passou | 0,003 s |
| `competicoes/test_schema_fatia3.py::test_migracao_fatia3_nao_importa_modelos` | Passou | 0,002 s |
| `competicoes/test_schema_fatia3.py::test_modelos_fatia3_reexportados` | Passou | 0,001 s |
| `competicoes/test_schema_fatia3.py::test_colunas_obrigatorias_fatia3` | Passou | 0,004 s |
| `competicoes/test_schema_fatia3.py::test_insercao_novos_tipos_ocorrencia` | Passou | 0,024 s |
| `competicoes/test_schema_fatia3.py::test_uq_suspensoes_chave_origem_e_check_jogos` | Passou | 0,025 s |
| `competicoes/test_schema_fatia3.py::test_uq_cumprimentos_partida_integrante` | Passou | 0,020 s |
| `competicoes/test_schema_fatia3.py::test_fk_composta_decisoes_grupo_edicao` | Passou | 0,014 s |
| `competicoes/test_schema_fatia3.py::test_relacionamentos_e_cascading_suspensao_cumprimento` | Passou | 0,059 s |
| `competicoes/test_schema_fatia3.py::test_downgrade_e_upgrade_fatia3` | Passou | 0,209 s |
| `competicoes/test_servico_ciclo_vida_desempate.py::TestCicloVidaEdicao::test_iniciar_edicao_sem_tabela_bloqueia_com_conflito` | Passou | 0,039 s |
| `competicoes/test_servico_ciclo_vida_desempate.py::TestCicloVidaEdicao::test_iniciar_edicao_com_tabela_e_idempotencia` | Passou | 0,052 s |
| `competicoes/test_servico_ciclo_vida_desempate.py::TestCicloVidaEdicao::test_bloqueio_alteracao_estrutural_com_tabela_gerada` | Passou | 0,071 s |
| `competicoes/test_servico_ciclo_vida_desempate.py::TestCicloVidaEdicao::test_excluir_edicao_com_partidas_apaga_em_cascata` | Passou | 0,064 s |
| `competicoes/test_servico_ciclo_vida_desempate.py::TestCicloVidaEdicao::test_finalizar_reabrir_e_cancelar_edicao_http` | Passou | 0,158 s |
| `competicoes/test_servico_ciclo_vida_desempate.py::TestCriteriosDisciplinaresEGolContra::test_gol_contra_e_cartoes_desempatam_classificacao` | Passou | 0,039 s |
| `competicoes/test_servico_ciclo_vida_desempate.py::TestDecisoesClassificacao::test_decisao_manual_resolve_empate_e_invalida_se_placar_mudar` | Passou | 0,145 s |
| `competicoes/test_servico_ciclo_vida_desempate.py::TestReaberturaFaseGrupos::test_encerrar_grupos_com_decisao_manual_e_reabrir_fase_grupos` | Passou | 0,213 s |
| `competicoes/test_servico_classificacao.py::test_obter_classificacao_edicao_nao_encontrada` | Passou | 0,006 s |
| `competicoes/test_servico_classificacao.py::test_obter_classificacao_mata_mata_retorna_vazio` | Passou | 0,019 s |
| `competicoes/test_servico_classificacao.py::test_obter_classificacao_pontos_corridos_estatisticas_completas` | Passou | 0,073 s |
| `competicoes/test_servico_classificacao.py::test_obter_classificacao_pontos_corridos_empate_persistente` | Passou | 0,037 s |
| `competicoes/test_servico_classificacao.py::test_obter_classificacao_grupos_separados` | Passou | 0,043 s |
| `competicoes/test_servico_classificacao.py::test_ruling_r28_placar_estritamente_por_ocorrencias_gol` | Passou | 0,040 s |
| `competicoes/test_servico_classificacao.py::test_helper_calcular_tabela_delegacao_pura` | Passou | 0,001 s |
| `competicoes/test_servico_classificacao.py::test_endpoint_obter_classificacao_sucesso` | Passou | 0,056 s |
| `competicoes/test_servico_classificacao.py::test_endpoint_obter_classificacao_404_edicao_inexistente` | Passou | 0,034 s |
| `competicoes/test_servico_classificacao.py::test_endpoint_obter_classificacao_401_nao_autenticado` | Passou | 0,024 s |
| `competicoes/test_servico_disciplina.py::test_reconciliacao_vermelho_segundo_amarelo_e_acumulo_idempotente` | Passou | 0,118 s |
| `competicoes/test_servico_disciplina.py::test_zeragem_amarelos_ao_encerrar_grupos_preserva_suspensao_ativa` | Passou | 0,092 s |
| `competicoes/test_servico_disciplina.py::test_cumprimento_suspensao_fluxo_completo_e_bloqueios` | Passou | 0,262 s |
| `competicoes/test_servico_disciplina.py::test_remocao_cartao_apos_cumprimento_coloca_suspensao_em_revisao` | Passou | 0,430 s |
| `competicoes/test_servico_disciplina.py::test_suspensao_manual_e_ajuste_com_auditoria_via_api` | Passou | 0,190 s |
| `competicoes/test_servico_disputa.py::TestGerarTabelaEdicao::test_gerar_tabela_pontos_corridos_sucesso` | Passou | 0,070 s |
| `competicoes/test_servico_disputa.py::TestGerarTabelaEdicao::test_gerar_tabela_recusa_se_nao_estiver_em_rascunho` | Passou | 0,037 s |
| `competicoes/test_servico_disputa.py::TestGerarTabelaEdicao::test_gerar_tabela_recusa_menos_de_2_equipes` | Passou | 0,032 s |
| `competicoes/test_servico_disputa.py::TestGerarTabelaEdicao::test_gerar_tabela_recusa_equipe_sem_integrantes_ativos` | Passou | 0,037 s |
| `competicoes/test_servico_disputa.py::TestGerarTabelaEdicao::test_gerar_tabela_mata_mata_com_folgas` | Passou | 0,083 s |
| `competicoes/test_servico_disputa.py::TestGerarTabelaEdicao::test_gerar_tabela_grupos_mata_mata_sucesso` | Passou | 0,082 s |
| `competicoes/test_servico_disputa.py::TestDesfazerTabelaEdicao::test_desfazer_tabela_sucesso` | Passou | 0,116 s |
| `competicoes/test_servico_disputa.py::TestDesfazerTabelaEdicao::test_desfazer_tabela_bloqueada_partida_em_andamento_ou_finalizada` | Passou | 0,058 s |
| `competicoes/test_servico_disputa.py::TestDesfazerTabelaEdicao::test_desfazer_tabela_bloqueada_se_partida_com_ocorrencias` | Passou | 0,059 s |
| `competicoes/test_servico_disputa.py::TestEncerrarFaseGrupos::test_encerrar_fase_grupos_sucesso` | Passou | 0,149 s |
| `competicoes/test_servico_disputa.py::TestEncerrarFaseGrupos::test_encerrar_fase_grupos_bloqueado_se_partidas_pendentes` | Passou | 0,082 s |
| `competicoes/test_servico_disputa.py::TestEncerrarFaseGrupos::test_encerrar_fase_grupos_bloqueado_se_empate_persistente` | Passou | 0,119 s |
| `competicoes/test_servico_disputa.py::TestEndpointsDisputaHTTP::test_endpoints_fluxo_completo` | Passou | 0,173 s |
| `competicoes/test_servico_partidas.py::test_ruling_r28_nenhuma_coluna_de_placar_em_partidas` | Passou | 0,005 s |
| `competicoes/test_servico_partidas.py::test_listar_partidas_com_filtros_e_placar_agregado` | Passou | 0,097 s |
| `competicoes/test_servico_partidas.py::test_agendar_partida_data_hora_local_e_limpeza` | Passou | 0,127 s |
| `competicoes/test_servico_partidas.py::test_agendar_partida_inexistente_lanca_nao_encontrado` | Passou | 0,031 s |
| `competicoes/test_servico_partidas.py::test_registrar_resultado_simples_com_ocorrencias_gol` | Passou | 0,100 s |
| `competicoes/test_servico_partidas.py::test_idempotencia_mesma_chave_mesmo_payload_retorna_resultado` | Passou | 0,129 s |
| `competicoes/test_servico_partidas.py::test_idempotencia_mesma_chave_payload_divergente_lanca_conflito` | Passou | 0,111 s |
| `competicoes/test_servico_partidas.py::test_registrar_resultado_edicao_rascunho_lanca_conflito` | Passou | 0,062 s |
| `competicoes/test_servico_partidas.py::test_re_registrar_resultado_exige_reabertura_e_substitui_ocorrencias` | Passou | 0,157 s |
| `competicoes/test_servico_partidas.py::test_registrar_resultado_mata_mata_avanca_vencedor_e_atualiza_proxima_partida` | Passou | 0,114 s |
| `competicoes/test_servico_partidas.py::test_registrar_resultado_com_penaltis_em_empate_mata_mata` | Passou | 0,104 s |
| `competicoes/test_servico_partidas.py::test_api_listar_partidas` | Passou | 0,077 s |
| `competicoes/test_servico_partidas.py::test_api_agendar_partida_como_coordenador` | Passou | 0,094 s |
| `competicoes/test_servico_partidas.py::test_api_agendar_partida_permissao_negada_para_professor` | Passou | 0,062 s |
| `competicoes/test_servico_partidas.py::test_api_registrar_resultado_simples` | Passou | 0,118 s |
| `competicoes/test_servico_partidas.py::test_api_registrar_resultado_sem_idempotency_key_recusa` | Passou | 0,069 s |
| `competicoes/test_servico_partidas.py::test_api_registrar_resultado_com_gols_negativos_recusa_422` | Passou | 0,066 s |
| `competicoes/test_servico_sumula.py::test_primeira_ocorrencia_inicia_partida_e_calcula_placar_com_gol_contra` | Passou | 0,357 s |
| `competicoes/test_servico_sumula.py::test_idempotencia_ocorrencia_mesma_chave_e_conflito_payload_divergente` | Passou | 0,102 s |
| `competicoes/test_servico_sumula.py::test_segundo_amarelo_gera_expulsao_derivada_e_remocao_em_cascata` | Passou | 0,149 s |
| `competicoes/test_servico_sumula.py::test_integrante_suspenso_aparece_em_alertas_mas_nao_bloqueia_ocorrencia` | Passou | 0,115 s |
| `competicoes/test_servico_sumula.py::test_atribuir_autor_ocorrencia_em_partida_finalizada_exige_motivo_e_preserva_chaveamento` | Passou | 0,149 s |
| `competicoes/test_servico_sumula.py::test_registrar_resultado_simples_preserva_gols_identificados_e_recusa_reducao_abaixo` | Passou | 0,189 s |
| `competicoes/test_servico_sumula.py::test_reabrir_partida_mata_mata_invalida_vagas_e_bloqueia_se_descendente_iniciou` | Passou | 0,218 s |
| `competicoes/test_servico_sumula.py::test_reabrir_jogo_ida_bloqueado_se_jogo_volta_iniciou` | Passou | 0,065 s |
| `competicoes/test_servico_sumula.py::test_artilharia_edicao_e_endpoints_rest` | Passou | 0,197 s |
| `competicoes/test_servico_sumula.py::test_cancelar_partida_sem_ocorrencias_e_reabrir_para_agendada` | Passou | 0,134 s |
| `competicoes/test_servico_sumula.py::test_finalizar_mata_mata_empatado_exige_penaltis_e_reconcilia_sancoes` | Passou | 0,264 s |
| `escolinha/test_alunos.py::test_cadastro_aluno_conflito_horario_rollback` | Passou | 0,914 s |
| `escolinha/test_alunos_correcoes.py::test_put_aluno_apaga_opcional_com_null` | Passou | 0,717 s |
| `escolinha/test_alunos_correcoes.py::test_put_aluno_remove_foto` | Passou | 0,691 s |
| `escolinha/test_alunos_correcoes.py::test_upload_webp_aceito` | Passou | 0,662 s |
| `escolinha/test_alunos_correcoes.py::test_upload_6mb_recusado` | Passou | 1,364 s |
| `escolinha/test_alunos_correcoes.py::test_cadastro_recusado_nao_deixa_orfao` | Passou | 0,741 s |
| `escolinha/test_alunos_correcoes.py::test_cadastro_recusado_por_erro_de_banco_nao_deixa_orfao` | Passou | 0,671 s |
| `escolinha/test_alunos_correcoes.py::test_criar_aluno_sem_documentos_422` | Passou | 0,692 s |
| `escolinha/test_alunos_correcoes.py::test_previa_exclusao_aluno` | Passou | 0,695 s |
| `escolinha/test_alunos_correcoes.py::test_previa_exclusao_turma` | Passou | 0,731 s |
| `escolinha/test_auth.py::test_criar_usuario_e_login` | Passou | 0,451 s |
| `escolinha/test_auth.py::test_restricao_de_perfil_usuario` | Passou | 0,430 s |
| `escolinha/test_auth_correcoes.py::test_usuario_com_troca_pendente_bloqueado_na_api` | Passou | 0,432 s |
| `escolinha/test_auth_correcoes.py::test_usuario_com_troca_pendente_pode_trocar_senha_e_ver_me` | Passou | 0,848 s |
| `escolinha/test_auth_correcoes.py::test_gestao_de_usuarios_exclusiva_do_admin` | Passou | 1,275 s |
| `escolinha/test_auth_correcoes.py::test_admin_gerencia_todos_os_perfis` | Passou | 1,067 s |
| `escolinha/test_auth_correcoes.py::test_perfil_assistente_nao_existe_mais` | Passou | 0,843 s |
| `escolinha/test_conftest_isolamento.py::test_conftest_nao_usa_banco_fixo_na_raiz` | Passou | 0,001 s |
| `escolinha/test_conftest_isolamento.py::test_nenhum_banco_de_teste_na_raiz` | Passou | 0,001 s |
| `escolinha/test_integration_fluxo1_auth.py::test_integration_flow_auth` | Passou | 1,889 s |
| `escolinha/test_integration_fluxo2_alocacao.py::test_integration_flow_allocation` | Passou | 0,730 s |
| `escolinha/test_routers_all.py::test_database_url_not_set` | Passou | 0,003 s |
| `escolinha/test_routers_all.py::test_get_db` | Passou | 0,001 s |
| `escolinha/test_routers_all.py::test_main_allowed_origins_and_mkdir` | Passou | 0,227 s |
| `escolinha/test_routers_all.py::test_root_and_health_endpoints` | Passou | 0,290 s |
| `escolinha/test_routers_all.py::test_auth_routes` | Passou | 1,669 s |
| `escolinha/test_routers_all.py::test_locais_arbitros_modalidades` | Passou | 0,568 s |
| `escolinha/test_routers_all.py::test_professores_turmas_matriculas_presencas` | Passou | 0,896 s |
| `escolinha/test_routers_all.py::test_alunos_atletas_and_files` | Passou | 0,856 s |
| `escolinha/test_routers_coverage.py::test_salvar_arquivo_direct` | Passou | 0,001 s |
| `escolinha/test_routers_coverage.py::test_salvar_foto_atleta_direct` | Passou | 0,002 s |
| `escolinha/test_routers_coverage.py::test_auth_coverage` | Passou | 1,480 s |
| `escolinha/test_routers_coverage.py::test_alunos_coverage` | Passou | 1,694 s |
| `escolinha/test_routers_coverage.py::test_atletas_coverage` | Passou | 0,454 s |
| `escolinha/test_routers_coverage.py::test_matriculas_coverage` | Passou | 1,633 s |
| `escolinha/test_routers_coverage.py::test_presencas_coverage` | Passou | 0,425 s |
| `escolinha/test_routers_coverage.py::test_professores_exception_coverage` | Passou | 0,616 s |
| `escolinha/test_routers_coverage.py::test_professores_coverage` | Passou | 1,296 s |
| `escolinha/test_routers_coverage.py::test_turmas_coverage` | Passou | 1,326 s |
| `escolinha/test_routers_coverage.py::test_extra_routers_coverage` | Passou | 1,232 s |
| `escolinha/test_security.py::test_get_current_active_user` | Passou | 0,003 s |
| `escolinha/test_security.py::test_password_hashing` | Passou | 0,593 s |
| `escolinha/test_security.py::test_create_access_token_custom_delta` | Passou | 0,001 s |
| `escolinha/test_security.py::test_create_access_token_default_delta` | Passou | 0,001 s |
| `escolinha/test_security.py::test_get_current_user_success` | Passou | 0,020 s |
| `escolinha/test_security.py::test_get_current_user_invalid_token` | Passou | 0,006 s |
| `escolinha/test_security.py::test_get_current_user_no_sub` | Passou | 0,006 s |
| `escolinha/test_security.py::test_get_current_user_not_found` | Passou | 0,007 s |
| `escolinha/test_security.py::test_check_roles` | Passou | 0,002 s |
| `escolinha/test_security.py::test_create_refresh_token_and_cleanup` | Passou | 0,028 s |
| `escolinha/test_security.py::test_security_production_secret_key_check` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_criar_professor_unitario` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_listar_professor_unitario` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_listar_professores_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_atualizar_professor_unitario` | Passou | 0,005 s |
| `escolinha/test_unit_services.py::test_excluir_professor_sucesso_unitario` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_excluir_professor_com_turmas_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_excluir_professor_inexistente_unitario` | Passou | 0,002 s |
| `escolinha/test_unit_services.py::test_dias_semana_str` | Passou | 0,001 s |
| `escolinha/test_unit_services.py::test_checar_conflito_agenda` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_criar_turma_horario_invalido_unitario` | Passou | 0,001 s |
| `escolinha/test_unit_services.py::test_criar_turma_conflito_unitario` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_criar_turma_sucesso_unitario` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_listar_turmas_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_atualizar_turma_unitario` | Passou | 0,005 s |
| `escolinha/test_unit_services.py::test_atualizar_turma_inexistente_unitario` | Passou | 0,001 s |
| `escolinha/test_unit_services.py::test_excluir_turma_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_cadastrar_aluno_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_cadastrar_aluno_duplicado_unitario` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_cadastrar_aluno_conflito_horario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_listar_alunos_unitario` | Passou | 0,005 s |
| `escolinha/test_unit_services.py::test_atualizar_aluno_unitario` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_excluir_aluno_sucesso_unitario` | Passou | 0,005 s |
| `escolinha/test_unit_services.py::test_criar_participante_unitario` | Passou | 0,001 s |
| `escolinha/test_unit_services.py::test_cadastrar_aluno_matricula_conflito_unitario` | Passou | 0,005 s |
| `escolinha/test_unit_services.py::test_cadastrar_aluno_exception_rollback_unitario` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_excluir_aluno_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_criar_matricula_unitario` | Passou | 0,002 s |
| `escolinha/test_unit_services.py::test_criar_matricula_conflito_unitario` | Passou | 0,001 s |
| `escolinha/test_unit_services.py::test_verificar_conflito_aluno_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_matriculas_listar_e_cancelar_unitario` | Passou | 0,006 s |
| `escolinha/test_unit_services.py::test_arbitros_crud_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_atletas_crud_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_locais_crud_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_modalidades_crud_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_excluir_modalidade_conflito_unitario` | Passou | 0,005 s |
| `escolinha/test_unit_services.py::test_registrar_presenca_lote_unitario` | Passou | 0,004 s |
| `escolinha/test_unit_services.py::test_registrar_presenca_lote_invalido_unitario` | Passou | 0,002 s |
| `escolinha/test_unit_services.py::test_listar_presencas_turma_data_unitario` | Passou | 0,003 s |
| `escolinha/test_unit_services.py::test_verificar_conflito_aluno_turma_nao_encontrada_unitario` | Passou | 0,001 s |
| `escolinha/test_unit_services.py::test_listar_presencas_sem_alunos_unitario` | Passou | 0,002 s |
| `escolinha/test_unit_services.py::test_registrar_presenca_matricula_invalida_unitario` | Passou | 0,002 s |
| `escolinha/test_utils.py::test_validar_cpf_valido` | Passou | 0,001 s |
| `escolinha/test_utils.py::test_validar_cpf_tamanho_invalido` | Passou | 0,001 s |
| `escolinha/test_utils.py::test_validar_cpf_digitos_iguais` | Passou | 0,001 s |
| `escolinha/test_utils.py::test_validar_cpf_primeiro_digito_invalido` | Passou | 0,001 s |
| `escolinha/test_utils.py::test_validar_cpf_segundo_digito_invalido` | Passou | 0,001 s |
| `migracoes/test_harness_mysql.py::test_comparar_schema_sem_divergencia_em_sqlite` | Passou | 0,574 s |
| `migracoes/test_harness_mysql.py::test_comparar_schema_detecta_coluna_faltante_no_banco` | Passou | 0,663 s |
| `migracoes/test_harness_mysql.py::test_comparar_schema_detecta_coluna_extra_e_indice_faltante` | Passou | 0,657 s |
| `migracoes/test_harness_mysql.py::test_harness_recusa_url_externa` | Passou | 0,004 s |
| `migracoes/test_harness_mysql.py::test_main_sem_url_falha_com_mensagem` | Passou | 0,001 s |
| `migracoes/test_harness_mysql.py::test_harness_recusa_url_com_nome_de_banco` | Passou | 0,001 s |
| `migracoes/test_harness_mysql.py::test_main_servidor_inacessivel_falha_sem_traceback` | Passou | 0,028 s |
| `migracoes/test_harness_mysql.py::test_schema_equivale_orm_em_mysql` | Pulado | 0,001 s |
| `migracoes/test_harness_mysql.py::test_unicidade_ignora_mecanismo_como_o_mysql_reflete` | Passou | 0,000 s |
| `migracoes/test_harness_mysql.py::test_indice_implicito_de_fk_e_ignorado_mas_indice_avulso_e_reportado` | Passou | 0,000 s |
| `migracoes/test_harness_mysql.py::test_alembic_config_aceita_senha_percent_encoded` | Passou | 0,001 s |
| `migracoes/test_harness_mysql.py::test_pk_atual_aceita_forma_mysql_e_vazia` | Passou | 0,000 s |
| `migracoes/test_harness_mysql.py::test_fks_atuais_sem_ondelete_nem_options` | Passou | 0,001 s |
| `migracoes/test_harness_mysql.py::test_tipos_e_defaults_na_forma_refletida_pelo_mysql` | Passou | 0,001 s |
| `migracoes/test_remove_perfil_assistente.py::test_upgrade_exclui_assistentes_e_limpa_referencias` | Passou | 0,610 s |
| `migracoes/test_remove_perfil_assistente.py::test_upgrade_aborta_se_assistente_vinculado_a_professor` | Passou | 0,648 s |
| `migracoes/test_remove_perfil_assistente.py::test_mysql_offline_reduz_enum_de_role` | Passou | 0,008 s |
| `migracoes/test_schema_migrations.py::test_upgrade_empty_sqlite_matches_current_schema_and_constraints` | Passou | 0,625 s |
| `migracoes/test_schema_migrations.py::test_repeated_upgrade_preserves_existing_data` | Passou | 0,590 s |
| `migracoes/test_schema_migrations.py::test_mysql_offline_upgrade_compiles_initial_schema` | Passou | 0,101 s |
| `migracoes/test_schema_migrations.py::test_baseline_roundtrip_em_banco_vazio` | Passou | 0,759 s |
| `migracoes/test_schema_migrations.py::test_importing_api_does_not_create_database_schema` | Passou | 1,013 s |
| `migracoes/test_schema_migrations.py::test_cadeia_linear_baseline_e_consolidacao` | Passou | 0,004 s |
| `migracoes/test_schema_migrations.py::test_env_sem_metadata_por_padrao` | Passou | 0,002 s |
| `migracoes/test_schema_migrations.py::test_autogenerate_sem_metadata_injetado_nao_gera_ddl` | Passou | 0,014 s |
| `migracoes/test_schema_migrations.py::test_autogenerate_com_metadata_injetado_gera_create_table` | Passou | 0,243 s |

## Apêndice B — Casos E2E (Playwright)

| Caso de teste | Resultado | Tempo |
| --- | --- | --- |
| `classificacao.spec.ts::visualiza aba Classificação em pontos corridos com cabeçalhos e dados computados` | Passou | 2,198 s |
| `classificacao.spec.ts::exibe banner de empate persistente quando houver empates não resolvidos` | Passou | 0,687 s |
| `classificacao.spec.ts::visualiza chaveamento eliminatório (bracket) com fases, duelos e destaques` | Passou | 0,792 s |
| `classificacao.spec.ts::na aba Classificação de campeonato MATA_MATA, orienta ir para a aba Jogos` | Passou | 0,606 s |
| `correcoes-alunos.spec.ts::botão do topo diz "Novo aluno" e não "Nova matrícula"` | Passou | 1,151 s |
| `correcoes-alunos.spec.ts::turma e documentos são validados como obrigatórios antes do envio` | Passou | 1,779 s |
| `correcoes-alunos.spec.ts::telefone formatado (62) 99999-1234 no formulário e na lista, foto ou iniciais e URL da API sem localhost:8000 fixo` | Passou | 1,442 s |
| `correcoes-alunos.spec.ts::edição mostra e salva turmas, permite cancelar matrícula, remove foto e apaga campo opcional` | Passou | 3,507 s |
| `correcoes-alunos.spec.ts::diálogo de exclusão mostra matrículas e presenças e excluir com busca ativa mantém lista consistente` | Passou | 1,585 s |
| `correcoes-classificacao.spec.ts::configuração mostra e salva a ordem dos desempates e os jogos de suspensão` | Passou | 1,796 s |
| `correcoes-classificacao.spec.ts::pontos corridos: mensagem sem chaveamento e tabela sem zona; aba no endereço` | Passou | 1,831 s |
| `correcoes-classificacao.spec.ts::decisão mostra responsável e as linhas decididas têm marca` | Passou | 1,519 s |
| `correcoes-classificacao.spec.ts::finalizar pede confirmação, reabrir mostra sucesso e a visão geral mostra o campeão` | Passou | 2,399 s |
| `correcoes-classificacao.spec.ts::tabela de grupo mostra todas as colunas sem rolagem em 1440 px` | Passou | 1,286 s |
| `correcoes-classificacao.spec.ts::card Artilheiro mostra os empatados` | Passou | 1,344 s |
| `correcoes-classificacao.spec.ts::editar competição e edição; nome repetido aparece abaixo do campo` | Passou | 2,472 s |
| `correcoes-disciplina.spec.ts::DF-RT14-01 (sem Jogo undefined), DF-RT14-03 (toasts de sucesso) e DF-RT14-04 (artilharia compartilhada)` | Passou | 3,272 s |
| `correcoes-elencos.spec.ts::DF-RT11-01: inativar integrante pede confirmação e permite reativar` | Passou | 2,112 s |
| `correcoes-elencos.spec.ts::PD-RT11-01: busca de competidor e importação de aluno marcam Já inscrito e desabilitam inscrição` | Passou | 1,485 s |
| `correcoes-elencos.spec.ts::PD-RT11-03: renomeia competidor na busca e exibe campos editáveis de camisa e posição` | Passou | 1,769 s |
| `correcoes-elencos.spec.ts::DF-RT11-02 e PD-RT11-02: copiar elenco escolhe edição pelo nome e copia apenas integrantes ativos` | Passou | 1,116 s |
| `correcoes-escolinha.spec.ts::DF-RT02-02 e PD-RT02-02: CPF e contato formatados na lista/formulário e busca por CPF e usuário` | Passou | 2,309 s |
| `correcoes-escolinha.spec.ts::DF-RT02-01: excluir com busca ativa mantém a busca e não esvazia a lista ao limpar` | Passou | 1,772 s |
| `correcoes-escolinha.spec.ts::PD-RT02-03: bloqueio de exclusão exibe o detail retornado pela API` | Passou | 1,653 s |
| `correcoes-escolinha.spec.ts::DF-RT03-02 e PD-RT03-02: trilha começa em Dashboard e horário invertido é bloqueado na tela` | Passou | 2,393 s |
| `correcoes-escolinha.spec.ts::PD-RT03-01: diálogo de exclusão de turma mostra quantas matrículas e presenças serão apagadas` | Passou | 1,532 s |
| `correcoes-escolinha.spec.ts::DF-RT04-01, PD-RT04-02 e PD-RT04-03: erro duplicado da API, edição e bloqueio de exclusão` | Passou | 2,835 s |
| `correcoes-escolinha.spec.ts::PD-RT05-01: diálogo marca "Já matriculado" e desabilita a turma atual do aluno` | Passou | 1,620 s |
| `correcoes-escolinha.spec.ts::PD-RT06-01 e PD-RT06-03: editar perfil e ocultar Excluir na própria conta` | Passou | 1,921 s |
| `correcoes-escolinha.spec.ts::gestão de usuários é exclusiva do administrador: coordenador vê acesso restrito` | Passou | 1,065 s |
| `correcoes-escolinha.spec.ts::DF-RT07-01, PD-RT07-01, PD-RT07-02 e PD-RT08-01: modal de competição, rótulo Modalidades, links de alunos e gráfico acessível` | Passou | 2,908 s |
| `correcoes-escolinha.spec.ts::DF-RT07-02 e DF-RT07-03: professor não vê ações de cadastro e Fazer chamada abre aba Frequência` | Passou | 3,344 s |
| `correcoes-eventos.spec.ts::DF-RT15-04, DF-RT15-05, DF-RT15-06 e PD-RT15-02: datas invertidas no campo, toast de sucesso, formulário limpo e nome duplicado no campo` | Passou | 1,579 s |
| `correcoes-eventos.spec.ts::DF-RT15-06 e DF-RT15-07: criar edição, editar evento, editar edição do evento e arquivar` | Passou | 3,153 s |
| `correcoes-eventos.spec.ts::DF-RT15-01, DF-RT15-02 e PD-RT15-01: vincular competição existente, listar com link, e excluir evento em cascata com prévia e confirmação pelo nome` | Passou | 1,562 s |
| `correcoes-jogos.spec.ts::gerar a tabela atualiza estado e chaveamento sem recarregar; números e siglas` | Passou | 1,459 s |
| `correcoes-jogos.spec.ts::pênaltis só no mata-mata, erro antigo some e chaveamento recarrega após encerrar` | Passou | 2,897 s |
| `correcoes-jogos.spec.ts::remover ocorrência pede confirmação e, em jogo reaberto, motivo; gol do placar simples sem 0'` | Passou | 2,680 s |
| `correcoes-jogos.spec.ts::edição cancelada esconde Agendar, Lançar placar e Reabrir` | Passou | 1,383 s |
| `correcoes-portal.spec.ts::jogos ordenados grupos → semifinal → 3º lugar → final e card mostra Mata-mata concluído (DF-RT16-02, DF-RT16-03)` | Passou | 1,801 s |
| `correcoes-portal.spec.ts::card da home mostra contagem real de jogos em pontos corridos (DF-RT16-03)` | Passou | 0,815 s |
| `correcoes-portal.spec.ts::público não vê "Rascunho" e vê "Em breve" na home, competição e edição (DF-RT16-04)` | Passou | 1,682 s |
| `correcoes-portal.spec.ts::Não encontrado e Recurso descontinuado têm cabeçalho do portal e link funcional para Competições (DF-RT16-05)` | Passou | 1,756 s |
| `correcoes-portal.spec.ts::Chaveamento público mostra placar, pênaltis e descrições legíveis sem enum (DF-RT16-01, DF-RT16-06)` | Passou | 1,022 s |
| `correcoes-shell.spec.ts::rota interna sem login vai para o login e volta para ela` | Passou | 1,230 s |
| `correcoes-shell.spec.ts::redirect para fora do app é ignorado` | Passou | 1,176 s |
| `correcoes-shell.spec.ts::dois erros seguidos mostram uma única notificação` | Passou | 0,669 s |
| `correcoes-shell.spec.ts::fechar a notificação não fecha o diálogo aberto` | Passou | 0,907 s |
| `correcoes-shell.spec.ts::foco volta ao avatar ao fechar Alterar senha` | Passou | 1,087 s |
| `correcoes-shell.spec.ts::troca obrigatória abre sem botão de fechar e a API também a exige` | Passou | 1,122 s |
| `correcoes-shell.spec.ts::confirmação por texto só libera com o texto exato` | Passou | 0,875 s |
| `correcoes-shell.spec.ts::abas sem rolagem vertical` | Passou | 0,381 s |
| `correcoes-shell.spec.ts::coordenador não vê o item Usuários no menu` | Passou | 1,193 s |
| `disciplina.spec.ts::Cenário 1: visualiza suspensões automáticas, controle de cartões e artilharia oficial` | Passou | 1,583 s |
| `disciplina.spec.ts::Cenário 2: registra cumprimento de suspensão formal em partida finalizada posterior` | Passou | 2,048 s |
| `disciplina.spec.ts::Cenário 3: cria suspensão manual e ajusta situação com justificativa obrigatória` | Passou | 2,078 s |
| `disciplina.spec.ts::Cenário 4: destaca visualmente suspensão em estado EM_REVISAO e exibe botão Revisar` | Passou | 1,586 s |
| `elencos.spec.ts::cadastra terceiro, importa aluno e inscreve no elenco` | Passou | 2,221 s |
| `elencos.spec.ts::importar o mesmo aluno duas vezes não duplica` | Passou | 1,733 s |
| `elencos.spec.ts::inscrever competidor já inscrito na edição mostra conflito` | Passou | 0,950 s |
| `elencos.spec.ts::copiar elenco da edição anterior cria inscrições novas` | Passou | 1,111 s |
| `elencos.spec.ts::camisa repetida é aceita com aviso, não bloqueio` | Passou | 1,104 s |
| `elencos.spec.ts::exclui equipe pelo menu "⋯" com confirmação (edição em rascunho)` | Passou | 1,108 s |
| `estrutura.spec.ts::sidebar recolhida persiste após recarregar` | Passou | 1,246 s |
| `estrutura.spec.ts::abaixo de 1024px o menu abre pelo botão ☰` | Passou | 0,936 s |
| `estrutura.spec.ts::trilha mostra Competições / <nome>` | Passou | 0,954 s |
| `estrutura.spec.ts::menu do usuário sai do sistema` | Passou | 1,397 s |
| `exclusao.spec.ts::excluir edição mantém a competição; excluir competição leva tudo` | Passou | 2,945 s |
| `jogos.spec.ts::visualiza aba Jogos, gera tabela, agenda partida e lança placar simples` | Passou | 2,266 s |
| `jogos.spec.ts::registra resultado por W.O. atribuindo vitória regulamentar e testa filtros` | Passou | 2,043 s |
| `organizacao.spec.ts::cria competição independente e troca o formato descartando config incompatível` | Passou | 1,710 s |
| `organizacao.spec.ts::edição fora do período do evento mostra o erro do backend` | Passou | 1,625 s |
| `organizacao.spec.ts::visão geral mostra jogos realizados e pendência de jogos sem data` | Passou | 1,353 s |
| `organizacao.spec.ts::falha de carregamento mostra erro com tentar novamente` | Passou | 0,635 s |
| `portal.spec.ts::visitante navega da vitrine até a edição publicada` | Passou | 1,197 s |
| `portal.spec.ts::edição não publicada mostra não encontrado` | Passou | 0,711 s |
| `portal.spec.ts::falha de rede mostra erro com tentar novamente e recupera` | Passou | 0,816 s |
| `portal.spec.ts::falha ao atualizar mantém os dados em tela e oferece nova tentativa` | Passou | 11,712 s |
| `portal.spec.ts::vitrine separa em andamento, próximas e encerradas` | Passou | 1,598 s |
| `portal.spec.ts::jogo em andamento aparece no topo com Ao vivo` | Passou | 1,021 s |
| `sumula.spec.ts::Cenário 1: Súmula Detalhada — gol com autor, gol contra para o adversário, 2º amarelo derivando expulsão e finalização` | Passou | 1,670 s |
| `sumula.spec.ts::Cenário 2: Reabertura Justificada — bloqueio 409 quando jogo descendente iniciou e reabertura com justificativa` | Passou | 1,090 s |
| `sumula.spec.ts::Cenário 3: Resolução manual de empate persistente na classificação com reordenação e justificativa` | Passou | 1,159 s |
| `tema.spec.ts::primeira visita segue prefers-color-scheme` | Passou | 0,523 s |
| `tema.spec.ts::troca manual persiste após recarregar` | Passou | 0,486 s |
| `tema.spec.ts::tokens mudam com o tema` | Passou | 0,656 s |
| `tema.spec.ts::alternar pelo botão persiste` | Passou | 1,224 s |
| `ui.spec.ts::dialog tem nome acessível igual ao título` | Passou | 0,476 s |
| `ui.spec.ts::Esc fecha só o modal do topo` | Passou | 0,876 s |
| `ui.spec.ts::foco volta ao gatilho ao fechar` | Passou | 0,539 s |
| `ui.spec.ts::ConfirmDialog só libera com o texto exato` | Passou | 0,938 s |
| `ui.spec.ts::ConfirmDialog mostra erro do onConfirm dentro do modal` | Passou | 0,759 s |
| `ui.spec.ts::tabs navegam por seta e ativam com Enter` | Passou | 0,487 s |
| `ui.spec.ts::menu suspenso fecha ao escolher item` | Passou | 0,579 s |
| `ui.spec.ts::tabela larga rola dentro do card a 390px sem rolagem horizontal da página` | Passou | 0,539 s |
| `ui.spec.ts::modal fecha por clique fora e pelo botão ×` | Passou | 0,922 s |
| `ui.spec.ts::menu tem Excluir como último item, depois de um separador` | Passou | 0,502 s |
| `ui.spec.ts::ConfirmDialog fecha depois de confirmar com sucesso` | Passou | 0,842 s |
| `ui.spec.ts::tema escuro: elementos com as mesmas classes de token têm as mesmas cores` | Passou | 0,452 s |
| `ui.spec.ts::tema escuro em portal: Input e título do modal usam as cores dos tokens` | Passou | 1,104 s |
