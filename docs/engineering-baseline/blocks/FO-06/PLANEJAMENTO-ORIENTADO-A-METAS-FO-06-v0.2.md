# FO-06 — Planejamento orientado a metas v0.2

01/12/2026 | Volume 05 — Gerenciamento | GES-FO-06-001. Abordagem aprovada pelo responsável do projeto; G00 e demais gates permanecem pendentes. Aplica a [diretriz global](../../global/management/PLANEJAMENTO-ORIENTADO-A-METAS-v0.1.md). Prevalece sobre a orientação de duração e sprints do planejamento v0.1, sem alterar EAP/tasks v0.2, especificação v0.4, 29 pacotes, 98 tasks, 23 RF, 36 TST, 18 QST, critérios e dependências. Os estudos de 16+2 e 28+6 semanas são históricos não vinculantes; [v0.1](PLANEJAMENTO-EXECUTIVO-FO-06-v0.1.md) e [matriz PERT](MATRIZ-EXECUTIVA-FO-06-v0.1.csv) permanecem para consulta. F07 não possui prazo.

## Roadmap de metas e gates

| Meta / fase | Gate | Pacotes EAP | Tasks vinculadas | Resultado verificável |
|---|---|---|---:|---|
| M01 / F00 | G00 | 1.1.1–1.1.3 | 9 | Recorte, baseline de metas, decisões bloqueantes iniciais e controles instalados |
| M02 / F01 | G01 | 1.2.1–1.2.5 | 18 | Fundação mínima, CORE, simuladores contratuais, Shell e CI |
| M03 / F02 | G02 | 1.3.1–1.3.5 | 19 | Agenda essencial: recursos, disponibilidade, políticas, configuração e reservas em memória |
| M04 / F03 | G03 | 1.4.1–1.4.4 | 12 | PostgreSQL, migrações, concorrência, idempotência, outbox, regressão |
| M05 / F04 | G04 | 1.5.1–1.5.4 | 15 | Lembretes, pré-confirmação, check-in e comparecimento |
| M06 / F05 | G05 | 1.6.1–1.6.4 | 14 | Liberação condicionada, fila, ofertas, encaixes e indicadores |
| M07 / F06 | G06 | 1.7.1–1.7.4 | 11 | Regressão, artefato reproduzível, evidências, As-Built isolado e aceite |
| Integração / F07 | G07 | Fora da EAP inicial | — | Provedores reais, L4/L5 externos e As-Built integrado |

M01–M07 são rótulos de acompanhamento, não IDs de tasks novos. 1.1.3-02 é recorrente, 1.1.3-03 fecha controles em G06. Por isso G00 exige 1.1.1-03, 1.1.2-03 e 1.1.3-01 e seus predecessores, não 9/9 tasks de F00. G06 exige o encerramento dos controles pela dependência original. G01–G06 preservam as saídas mínimas originais:
- G01: 1.2.1-03, 1.2.2-04, 1.2.3-05, 1.2.4-03, 1.2.5-03.
- G02: 1.3.1-03, 1.3.2-03, 1.3.3-04, 1.3.4-05, 1.3.5-04.
- G03: 1.4.1-03, 1.4.2-03, 1.4.3-03, 1.4.4-03.
- G04: 1.5.1-04, 1.5.2-04, 1.5.3-04, 1.5.4-03.
- G05: 1.6.1-03, 1.6.2-03, 1.6.3-04, 1.6.4-04.
- G06: 1.7.1-03, 1.7.2-03, 1.7.3-03, 1.7.4-02.
Todos os predecessores transitivos e critérios originais continuam obrigatórios. Rejeição de gate requer correção ou replanejamento explícito; nenhuma task é aceita apenas por passagem do tempo.

## Acompanhamento
Usar [matriz de metas](MATRIZ-METAS-FO-06-v0.2.csv) para execução; manter matriz PERT anterior como histórico, com campos de sprint/slots não vinculantes. Estado inicial NI, sem evidência; 0/98 tasks e 0/7 gates aceitos registrados nesta edição, sem inferir resultados de software. O progresso de F00 não exige conclusão dos controles transversais no G00. Gate e contagem são métricas separadas. Selecionar tarefas prontas respeitando precedências e QST; revisar a cada ciclo e, se útil, semanalmente. Proposta inicial de 2 agentes simultâneos e 15 h humanas/semana é hipótese de capacidade a confirmar, não compromisso. Teto de custo, responsáveis, tecnologias e questões críticas antes da autorização G00; estimar próximo incremento e medir realizado. Registrar timestamps de liberação, início, aceite, H/A/W, bloqueios, custo/tokens, evidência, SHA e decisão. Não atribuir prazo a G06 ou G07. Aplicar indicadores da diretriz global. A aprovação do modelo não é a autorização da construção.

## Estado e fontes
Aprovação da abordagem por solicitação de ajuste em 01/12/2026. Não aprova G00, não fecha QST nem declara teste/código implementado. Preservar histórico v0.1 e atualizar As-Built durante a construção. Próximo trabalho: fechar condições de G00 e selecionar primeiro incremento de F01 após aceite.

<!-- DESIGN: id=AUTO-FO06-TASK; mode=auto; source=MATRIZ-METAS-FO-06-v0.2.csv; intent=metas, tarefas e precedências sem inventar datas ou sprints -->
