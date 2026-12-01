# FO-06 — Planejamento executivo v0.1

> **Atualização vigente (01/12/2026):** a abordagem aprovada é o [Planejamento orientado a metas FO-06 v0.2](PLANEJAMENTO-ORIENTADO-A-METAS-FO-06-v0.2.md), com a [matriz de acompanhamento por metas](MATRIZ-METAS-FO-06-v0.2.csv). As referências de 16+2 e 28+6 semanas, slots e sprints fixos são estudos históricos não vinculantes. A EAP, as precedências, os critérios de aceite e os gates permanecem. G00 não foi autorizado por essa mudança.


01/12/2026 | Volume 05 — Gerenciamento | GES-FO-06-001 | **Proposta de baseline; não aprovada.**
Complementa [COMPLEMENTOS-FO-06-v0.1](COMPLEMENTOS-FO-06-v0.1.md), especificação v0.4, PDC v0.2, EAP/tasks v0.2. Fonte de catálogo: PDF consolidado original de 139 páginas, fichas 83–111 e gates p.112; roteiro p.113. Base documental conhecida: 8c52abca152265365f51b0c3f5b5ee506201bce8. Não confirma que todas as fontes anteriores estão no GitHub. Preserva 29 pacotes, 98 tasks, requisitos, critérios, gates e exclusões. Não implica G00 aprovado, código ou testes executados. F07 excluída do horizonte.

## Cenário e premissas

- 15 h humanas/semana (3 h no início de cada um dos cinco dias úteis); 2 agentes, 5 h/dia cada, 50 h/semana. Calendário relativo à D0, sem feriados.
- 97 tasks não recorrentes: PERT 137,58 h H, 440,38 h A, 69,33 h W. M é estimativa provável por complexidade da entrega, não medição. Para cada categoria H/A/W, O=0,5M; P=2M; E=(O+4M+P)/6=13M/12.
- Arredondar E de cada categoria para cima em slots de 15 min. Preparação humana = metade dos slots H arredondada para baixo, depois A, W, revisão H restante. Espera sem ocupação H/A. Gates usam 1 slot H cada.
- Nivelamento: maior duração remanescente na rede, empate por ID; precedências fim-início, capacidade por slot 1 H e 2 A, etapas podem pausar. Reserva semanal fixa de 1 h H e 2 h A no primeiro dia para 1.1.3-02, conservadoramente desde S01. Recorrência é transversal, não predecessor do início; manter registros até reconciliar 1.1.3-03 após 1.7.3-03. Não aplicar PERT à reserva fixa.
- 100 slots = 1 semana; slots a partir de zero, fim exclusivo. Sprint inicial = piso(início/100)+1; final = teto(fim/100).
- CPM lógico sem restrições de recursos, com durações arredondadas e gates, sem recorrência: 561,25 h úteis (22,45 semanas à janela de 25 h/semana). Nivelado: G06 slot 2723, S28. Reserva de 20% arredondada para cima: 6 semanas. Horizonte 28 + 6 = 34 semanas, não prazo aprovado. Referência anterior 16 + 2 semanas preservada.
- Carga nivelada (97 tasks + gates, sem reserva semanal): 153 h H, 445,75 h A, 88,25 h W. Provisionamento com 28 reservas semanais: 181 h H, 501,75 h A. Espera acumulada não é prazo adicional.
- Custo incremental = 501,75 × tarifa equivalente por hora de agente + CI/infra + tributos. Cenários ilustrativos R$1/3/5 por hora = R$501,75 / 1.505,25 / 2.508,75, sem afirmar tarifas reais. Definir teto antes de G00 e medir tokens, chamadas, minutos CI e custo em S01.
- WIP máximo 2 execuções automatizadas. Registrar realizado H/A/W, SHA, Actions, evidências, desvios e nova previsão em cada sprint. Gates exigem decisão explícita; rejeição replaneja.

## Marcos

| Fase | Gate | Slot de conclusão | Semana referencial anterior | Semana nivelada |
|---|---|---:|---:|---:|
| F00 Governança | G00 |163|1|2|
| F01 Fundação | G01 |512|3|6|
| F02 Agenda | G02 |1089|6|11|
| F03 Persistência | G03 |1569|8|16|
| F04 Comparecimento | G04 |1908|11|20|
| F05 Encaixes | G05 |2388|14|24|
| F06 Homologação | G06 |2723|16|28|

Predecessores de gates:
- G00: 1.1.1-03 1.1.2-03 1.1.3-01
- G01: 1.2.1-03 1.2.2-04 1.2.3-05 1.2.4-03 1.2.5-03
- G02: 1.3.1-03 1.3.2-03 1.3.3-04 1.3.4-05 1.3.5-04
- G03: 1.4.1-03 1.4.2-03 1.4.3-03 1.4.4-03
- G04: 1.5.1-04 1.5.2-04 1.5.3-04 1.5.4-03
- G05: 1.6.1-03 1.6.2-03 1.6.3-04 1.6.4-04
- G06: 1.7.1-03 1.7.2-03 1.7.3-03 1.7.4-02

Cadeia crítica lógica (um caminho máximo): 1.1.1-01 → 1.1.1-02 → 1.1.1-03 → 1.1.2-01 → 1.1.2-02 → 1.1.2-03 → 1.1.3-01 → G00 → 1.2.2-01 → 1.2.2-02 → 1.2.2-03 → 1.2.2-04 → 1.2.3-01 → 1.2.3-05 → 1.2.4-01 → 1.2.4-02 → 1.2.4-03 → 1.2.5-02 → 1.2.5-03 → G01 → 1.3.1-01 → 1.3.3-01 → 1.3.3-02 → 1.3.3-03 → 1.3.2-02 → 1.3.2-03 → 1.3.4-01 → 1.3.4-02 → 1.3.4-03 → 1.3.4-04 → 1.3.4-05 → 1.3.5-01 → 1.3.5-02 → 1.3.5-03 → 1.3.5-04 → G02 → 1.4.1-01 → 1.4.1-02 → 1.4.1-03 → 1.4.2-01 → 1.4.2-02 → 1.4.2-03 → 1.4.3-01 → 1.4.3-02 → 1.4.3-03 → 1.4.4-01 → 1.4.4-02 → 1.4.4-03 → G03 → 1.5.1-01 → 1.5.1-02 → 1.5.1-03 → 1.5.2-03 → 1.5.2-04 → 1.5.3-04 → 1.5.4-01 → 1.5.4-02 → 1.5.4-03 → G04 → 1.6.1-01 → 1.6.1-02 → 1.6.1-03 → 1.6.2-03 → 1.6.3-01 → 1.6.3-02 → 1.6.3-03 → 1.6.3-04 → 1.6.4-01 → 1.6.4-02 → 1.6.4-03 → 1.6.4-04 → G05 → 1.7.1-01 → 1.7.1-02 → 1.7.1-03 → 1.7.2-01 → 1.7.2-02 → 1.7.2-03 → 1.7.3-01 → 1.7.3-02 → 1.7.3-03 → 1.1.3-03 → 1.7.4-01 → 1.7.4-02 → G06.

Paralelismo: F01 infraestrutura/CI e CORE, depois fakes; F02 Resource e Policy; F04 Reminder, Confirmation e Attendance; F05 liberação e fila. F03 tem cadeia serial; alterações das precedências requerem decisão registrada. A disponibilidade humana diária e validações alongam o cenário; recalibrar após S01.

## Sprints

H/A/W em horas por semana, sem as reservas fixas; conclusão prevista não é aceite.
| Sprint | Tasks com término previsto | H/A/W | Gate |
|---|---|---|---|
| S1 | 1.1.1-01, 1.1.1-02, 1.1.1-03, 1.1.2-01 | 6/8.25/2.5 | — |
| S2 | 1.1.2-02, 1.1.2-03, 1.1.3-01, 1.2.1-01, 1.2.2-01 | 7.25/17.25/2.5 | G00 |
| S3 | 1.2.1-02, 1.2.1-03, 1.2.2-02, 1.2.2-03, 1.2.2-04 | 9.5/28.75/4.5 | — |
| S4 | 1.2.3-01, 1.2.3-02, 1.2.3-03, 1.2.3-04, 1.2.3-05, 1.2.5-01 | 6.25/20.75/5 | — |
| S5 | 1.2.4-01, 1.2.4-02, 1.2.4-03, 1.2.5-02 | 5.25/13.5/3.25 | — |
| S6 | 1.2.5-03, 1.3.1-01, 1.3.1-02, 1.3.3-01 | 7.25/19.5/5.25 | G01 |
| S7 | 1.3.1-03, 1.3.2-01, 1.3.2-02, 1.3.3-02, 1.3.3-03, 1.3.3-04 | 8/22.75/4 | — |
| S8 | 1.3.2-03, 1.3.4-01 | 3.75/14.25/3 | — |
| S9 | 1.3.4-02, 1.3.4-03 | 4.75/13.25/2 | — |
| S10 | 1.3.4-04, 1.3.4-05, 1.3.5-01 | 3.5/14.25/2.75 | — |
| S11 | 1.3.5-02, 1.3.5-03, 1.3.5-04 | 5.5/12/2.5 | G02 |
| S12 | 1.4.1-01, 1.4.1-02 | 4.75/15.25/2 | — |
| S13 | 1.4.1-03, 1.4.2-01 | 4/16.25/2 | — |
| S14 | 1.4.2-02, 1.4.2-03 | 3.25/15.5/3.25 | — |
| S15 | 1.4.3-01, 1.4.3-02, 1.4.3-03 | 5/14.5/2.5 | — |
| S16 | 1.4.4-01, 1.4.4-02, 1.4.4-03, 1.5.1-01 | 5.25/11.75/4 | G03 |
| S17 | 1.5.1-02, 1.5.1-03, 1.5.2-01, 1.5.2-02 | 8.75/26/3.75 | — |
| S18 | 1.5.1-04, 1.5.2-03, 1.5.2-04, 1.5.3-01, 1.5.3-02, 1.5.3-03 | 7.75/27.25/5 | — |
| S19 | 1.5.3-04, 1.5.4-01, 1.5.4-02 | 4.75/16.25/2.75 | — |
| S20 | 1.5.4-03, 1.6.1-01, 1.6.2-01 | 6.5/24/4.5 | G04 |
| S21 | 1.6.1-02, 1.6.1-03, 1.6.2-02, 1.6.2-03, 1.6.3-01 | 7/9.75/3.25 | — |
| S22 | 1.6.3-02 | 2.75/17.5/2 | — |
| S23 | 1.6.3-03, 1.6.3-04, 1.6.4-01 | 5.25/13/2 | — |
| S24 | 1.6.4-02, 1.6.4-03, 1.6.4-04 | 5/15.25/2.75 | G05 |
| S25 | 1.7.1-01, 1.7.1-02, 1.7.1-03, 1.7.2-01 | 5.5/9.75/3.75 | — |
| S26 | 1.7.2-02, 1.7.2-03 | 3.25/16.25/2.5 | — |
| S27 | 1.1.3-03, 1.7.3-01, 1.7.3-02, 1.7.3-03 | 5.25/12.25/4 | — |
| S28 | 1.7.4-01, 1.7.4-02 | 2/0.75/1 | G06 |

S29–34: reserva gerencial, sem atribuir funcionalidades novas. Pronto: dependências aceitas, decisões críticas resolvidas, saída verificável. Concluído: evidências, revisão e aceite, não apenas merge.

## Questões abertas (18 QST)

Todas abertas. Encaminhamento proposto, não decisão de engenharia.
| QST | Questão | Papel candidato | Resolver antes |
|---|---|---|---|
|001|Chave, reconciliação e retries|FO-06 / CORE|F01–F02|
|002|Cancelamento, lead time, bloqueios, zona|Produto / domínio|F02|
|003|Autoridade contextual e delegação|IAM / Produto|F01|
|004|CRM e catálogo|FO-02 / FO-05|Fake F01; real F07|
|005|Concorrência, ORM, migrações|Arquitetura / Dados|F03; invariantes F02|
|006|Privacidade, recuperação, observabilidade, capacidade|CORE / Operação|Mínimo F01; dados F03; F06|
|007|Jornadas 002–005 e classes|FO-06|F02 e incrementos|
|008|Provedor, promoção e rollback|Infraestrutura|Lab F01; produção F07|
|009|Horários padrão e janelas locais|Produto / FO-06|F02|
|010|Confirmação, tolerância, check-in, ausência|Produto / FO-06|F04|
|011|Canal, template, opt-in, callbacks|FO-01 / Produto|Fake F04; real F07|
|012|Retenção, retry, UNKNOWN, restore jobs|CORE / FO-06|F03/F04|
|013|Precedência e autoridade das políticas|Produto / IAM|F02; ampliar F04|
|014|Condição, tolerância, comunicação e modo|Produto / FO-06|F05|
|015|Prioridade, desempate, oferta e validade|Produto / FO-06|F05|
|016|Janela residual, buffers, constraint, correção|Arquitetura / Produto|F03/F05|
|017|CORE mínimo, IAM, contratos e teste|Arquitetura / CORE|F01; troca F07|
|018|Retenção evidência, recuperação jobs, metas|Qualidade / Operação|F01/F04/F05/F06|

## Matriz das 98 tasks

* = caminho crítico lógico; H/A/W em horas; O e P derivam de M pelas fórmulas acima. Todos os itens NI, sem evidências. 1.1.3-02 é recorrente (reserva semanal fixa), não tarefa contínua exclusiva. Slots indicam janela entre início e término, não execução ininterrupta.
| ID | Atividade | Precedências originais | M H/A/W | E H/A/W | Slots início–fim | Sprints |
|---|---|---|---|---|---|---|
| 1.1.1-01 * | Reconciliar a especificação vigente | — | 1/2/0.25 | 1.08/2.17/0.27 | 4–23 | S1–S1 |
| 1.1.1-02 * | Dispor questões abertas e fronteiras | 1.1.1-01 | 1.5/2/0.25 | 1.63/2.17/0.27 | 23–44 | S1–S1 |
| 1.1.1-03 * | Registrar aprovação do recorte | 1.1.1-02 | 0.5/0.5/0.25 | 0.54/0.54/0.27 | 44–52 | S1–S1 |
| 1.1.2-01 * | Revisar e aprovar EAP e catálogo de tasks | 1.1.1-03 | 1/2/0.25 | 1.08/2.17/0.27 | 60–83 | S1–S1 |
| 1.1.2-02 * | Definir premissas de execução | 1.1.2-01 | 1/0.5/0.25 | 1.08/0.54/0.27 | 83–105 | S1–S2 |
| 1.1.2-03 * | Estimar e estabelecer baseline executiva | 1.1.2-02 | 2/4/0.25 | 2.17/4.33/0.27 | 105–142 | S2–S2 |
| 1.1.3-01 * | Instalar controles de projeto | 1.1.2-03 | 0.5/2/0.25 | 0.54/2.17/0.27 | 142–162 | S2–S2 |
| 1.1.3-02 | Manter controles por incremento | 1.1.3-01 | 1/2/0 | fixo semanal | 163–2661 | S2–S27 |
| 1.1.3-03 * | Reconciliar e encerrar controles | 1.7.3-03, 1.1.3-02 | 1/2/0.25 | 1.08/2.17/0.27 | 2661–2683 | S27–S27 |
| 1.2.1-01 | Criar estrutura limpa do projeto | G00 | 1/4/0.5 | 1.08/4.33/0.54 | 166–192 | S2–S2 |
| 1.2.1-02 | Configurar build e ambientes | 1.2.1-01 | 1/4/0.5 | 1.08/4.33/0.54 | 204–261 | S3–S3 |
| 1.2.1-03 | Criar pipeline inicial de CI | 1.2.1-02 | 1/4/0.5 | 1.08/4.33/0.54 | 261–289 | S3–S3 |
| 1.2.2-01 * | Especificar contexto e autoridade | G00 | 1.5/3/0.5 | 1.63/3.25/0.54 | 163–186 | S2–S2 |
| 1.2.2-02 * | Especificar erros e serviços transversais | 1.2.2-01 | 1.5/3/0.5 | 1.63/3.25/0.54 | 186–209 | S2–S3 |
| 1.2.2-03 * | Especificar persistência e eventos | 1.2.2-01, 1.2.2-02 | 2/4/0.5 | 2.17/4.33/0.54 | 209–247 | S3–S3 |
| 1.2.2-04 * | Revisar portas externas mínimas | 1.2.2-01, 1.2.2-02, 1.2.2-03 | 1.5/3/0.5 | 1.63/3.25/0.54 | 247–270 | S3–S3 |
| 1.2.3-01 * | Implementar fake de contexto e IAM | 1.2.2-04 | 1/4/0.5 | 1.08/4.33/0.54 | 270–307 | S3–S4 |
| 1.2.3-02 | Implementar fakes de CRM e catálogo | 1.2.2-04 | 1/4/0.5 | 1.08/4.33/0.54 | 280–310 | S3–S4 |
| 1.2.3-03 | Implementar fake de comunicação e eventos | 1.2.2-04 | 1/4/0.5 | 1.08/4.33/0.54 | 282–322 | S3–S4 |
| 1.2.3-04 | Implementar fakes transversais com estado | 1.2.2-04 | 1/4/0.5 | 1.08/4.33/0.54 | 284–332 | S3–S4 |
| 1.2.3-05 * | Verificar simuladores contra contratos | 1.2.3-01, 1.2.3-02, 1.2.3-03, 1.2.3-04 | 1/3/1 | 1.08/3.25/1.08 | 340–363 | S4–S4 |
| 1.2.4-01 * | Montar composition root e perfis | 1.2.1-03, 1.2.2-04, 1.2.3-05 | 1.5/6/0.5 | 1.63/6.50/0.54 | 363–408 | S4–S5 |
| 1.2.4-02 * | Construir Shell de laboratório | 1.2.4-01 | 1/4/0.5 | 1.08/4.33/0.54 | 408–442 | S5–S5 |
| 1.2.4-03 * | Executar prova vertical de integração | 1.2.4-02 | 1/3/1 | 1.08/3.25/1.08 | 442–465 | S5–S5 |
| 1.2.5-01 | Configurar harness unitário e de componente | 1.2.1-03, 1.2.2-04, 1.2.3-05 | 1/4/0.5 | 1.08/4.33/0.54 | 366–392 | S4–S4 |
| 1.2.5-02 * | Configurar harness HTTP e browser | 1.2.4-03, 1.2.5-01 | 1/3/1 | 1.08/3.25/1.08 | 465–488 | S5–S5 |
| 1.2.5-03 * | Integrar evidências ao CI e aceitar fundação | 1.2.5-02 | 1/3/1 | 1.08/3.25/1.08 | 488–511 | S5–S6 |
| 1.3.1-01 * | Formalizar fronteira Resource | G01 | 1.5/3/0.5 | 1.63/3.25/0.54 | 520–544 | S6–S6 |
| 1.3.1-02 | Implementar Resource e persistência em memória | 1.3.1-01 | 1/4/0.5 | 1.08/4.33/0.54 | 547–581 | S6–S6 |
| 1.3.1-03 | Verificar Resource e publicar interface | 1.3.1-02 | 1/3/1 | 1.08/3.25/1.08 | 581–608 | S6–S7 |
| 1.3.2-01 | Formalizar contrato de disponibilidade | 1.3.1-03, 1.3.3-01 | 1.5/3/0.5 | 1.63/3.25/0.54 | 611–648 | S7–S7 |
| 1.3.2-02 * | Implementar cálculo de horários | 1.3.2-01, 1.3.3-03 | 1.5/6/0.5 | 1.63/6.50/0.54 | 648–684 | S7–S7 |
| 1.3.2-03 * | Expor consulta e verificar Availability | 1.3.2-02 | 1/3/1 | 1.08/3.25/1.08 | 684–707 | S7–S8 |
| 1.3.3-01 * | Formalizar contratos Policy/Configuration | G01, 1.3.1-01 | 1.5/3/0.5 | 1.63/3.25/0.54 | 544–567 | S6–S6 |
| 1.3.3-02 * | Implementar regras de política vigentes | 1.3.3-01 | 1/4/0.5 | 1.08/4.33/0.54 | 567–605 | S6–S7 |
| 1.3.3-03 * | Implementar draft, validação e publicação | 1.3.3-02 | 1.5/6/0.5 | 1.63/6.50/0.54 | 608–644 | S7–S7 |
| 1.3.3-04 | Verificar wizard e configuração | 1.3.3-03, 1.3.1-03 | 1/3/1 | 1.08/3.25/1.08 | 651–689 | S7–S7 |
| 1.3.4-01 * | Formalizar contrato e invariantes Booking | 1.3.1-03, 1.3.2-03, 1.3.3-04 | 1.5/3/0.5 | 1.63/3.25/0.54 | 707–730 | S8–S8 |
| 1.3.4-02 * | Implementar criação e exclusividade | 1.3.4-01 | 2.5/10/1 | 2.71/10.83/1.08 | 730–810 | S8–S9 |
| 1.3.4-03 * | Implementar cancelamento e reagendamento | 1.3.4-02 | 2/8/1 | 2.17/8.67/1.08 | 810–867 | S9–S9 |
| 1.3.4-04 * | Implementar consulta e recuperação de operação | 1.3.4-03 | 1/4/0.5 | 1.08/4.33/0.54 | 867–905 | S9–S10 |
| 1.3.4-05 * | Verificar Booking no perfil em memória | 1.3.4-04 | 1/3/1 | 1.08/3.25/1.08 | 905–928 | S10–S10 |
| 1.3.5-01 * | Compor APIs reais da agenda | 1.3.1-03, 1.3.2-03, 1.3.3-04, 1.3.4-05 | 1/4/0.5 | 1.08/4.33/0.54 | 928–962 | S10–S10 |
| 1.3.5-02 * | Construir Agenda e detalhe da reserva | 1.3.5-01 | 1.5/6/0.5 | 1.63/6.50/0.54 | 962–1008 | S10–S11 |
| 1.3.5-03 * | Construir wizard e jornadas essenciais | 1.3.5-01, 1.3.5-02 | 2/8/1 | 2.17/8.67/1.08 | 1008–1065 | S11–S11 |
| 1.3.5-04 * | Homologar incremento essencial | 1.3.5-03 | 1/3/1 | 1.08/3.25/1.08 | 1065–1088 | S11–S11 |
| 1.4.1-01 * | Decidir mapeamento PostgreSQL e ORM | G02 | 2/4/0.5 | 2.17/4.33/0.54 | 1089–1131 | S11–S12 |
| 1.4.1-02 * | Criar esquema e migrações iniciais | 1.4.1-01 | 2/8/1 | 2.17/8.67/1.08 | 1131–1188 | S12–S12 |
| 1.4.1-03 * | Verificar esquema do zero | 1.4.1-02 | 2/8/1 | 2.17/8.67/1.08 | 1188–1245 | S12–S13 |
| 1.4.2-01 * | Implementar repositories SQL | 1.4.1-03 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1245–1284 | S13–S13 |
| 1.4.2-02 * | Implementar Unit of Work e concorrência | 1.4.2-01 | 2/8/1 | 2.17/8.67/1.08 | 1284–1341 | S13–S14 |
| 1.4.2-03 * | Executar suíte comum e testes SQL | 1.4.2-02 | 1/3/1 | 1.08/3.25/1.08 | 1341–1364 | S14–S14 |
| 1.4.3-01 * | Persistir registro idempotente | 1.4.2-03 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1364–1408 | S14–S15 |
| 1.4.3-02 * | Persistir outbox e histórico atômicos | 1.4.3-01 | 2/8/1 | 2.17/8.67/1.08 | 1408–1465 | S15–S15 |
| 1.4.3-03 * | Verificar perda de resposta e recuperação | 1.4.3-02 | 1/3/1 | 1.08/3.25/1.08 | 1465–1488 | S15–S15 |
| 1.4.4-01 * | Configurar perfil lab-postgres no CI | 1.4.1-03, 1.4.2-03, 1.4.3-03 | 1/4/0.5 | 1.08/4.33/0.54 | 1488–1522 | S15–S16 |
| 1.4.4-02 * | Reexecutar contrato, API e regressão | 1.4.4-01 | 1/3/1 | 1.08/3.25/1.08 | 1522–1545 | S16–S16 |
| 1.4.4-03 * | Homologar substituição da persistência | 1.4.4-02 | 1/3/1 | 1.08/3.25/1.08 | 1545–1568 | S16–S16 |
| 1.5.1-01 * | Formalizar fronteira temporal e dispatch | G03 | 1.5/3/0.5 | 1.63/3.25/0.54 | 1569–1592 | S16–S16 |
| 1.5.1-02 * | Implementar programação e revalidação | 1.5.1-01 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1604–1644 | S17–S17 |
| 1.5.1-03 * | Implementar dispatch e reconciliação | 1.5.1-02 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1644–1684 | S17–S17 |
| 1.5.1-04 | Verificar Reminder nos perfis | 1.5.1-03 | 1/3/1 | 1.08/3.25/1.08 | 1710–1763 | S18–S18 |
| 1.5.2-01 | Formalizar contrato de pré-confirmação | 1.5.1-01 | 1.5/3/0.5 | 1.63/3.25/0.54 | 1607–1630 | S17–S17 |
| 1.5.2-02 | Implementar solicitação e resposta | 1.5.2-01 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1630–1688 | S17–S17 |
| 1.5.2-03 * | Integrar Reminder e Booking | 1.5.2-02, 1.5.1-03 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1688–1748 | S17–S18 |
| 1.5.2-04 * | Verificar Confirmation | 1.5.2-03 | 1/3/1 | 1.08/3.25/1.08 | 1750–1784 | S18–S18 |
| 1.5.3-01 | Formalizar contrato de comparecimento | G03, 1.5.2-01 | 1.5/3/0.5 | 1.63/3.25/0.54 | 1648–1705 | S17–S18 |
| 1.5.3-02 | Implementar chegada e classificação | 1.5.3-01 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1705–1744 | S18–S18 |
| 1.5.3-03 | Implementar consultas de comparecimento | 1.5.3-02 | 1/4/0.5 | 1.08/4.33/0.54 | 1748–1782 | S18–S18 |
| 1.5.3-04 * | Verificar Attendance | 1.5.3-03, 1.5.2-04 | 1/3/1 | 1.08/3.25/1.08 | 1784–1807 | S18–S19 |
| 1.5.4-01 * | Ampliar persistência e adapters | 1.5.1-04, 1.5.2-04, 1.5.3-04 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1807–1844 | S19–S19 |
| 1.5.4-02 * | Integrar API, agenda e wizard | 1.5.4-01 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1844–1884 | S19–S19 |
| 1.5.4-03 * | Homologar incremento de comparecimento | 1.5.4-02 | 1/3/1 | 1.08/3.25/1.08 | 1884–1907 | S19–S20 |
| 1.6.1-01 * | Formalizar liberação e política de encaixe | G04 | 1.5/3/0.5 | 1.63/3.25/0.54 | 1908–1931 | S20–S20 |
| 1.6.1-02 * | Implementar elegibilidade e liberação | 1.6.1-01 | 2.5/10/1 | 2.71/10.83/1.08 | 1931–2010 | S20–S21 |
| 1.6.1-03 * | Verificar proteção e corrida de chegada | 1.6.1-02 | 1/3/1 | 1.08/3.25/1.08 | 2022–2045 | S21–S21 |
| 1.6.2-01 | Formalizar fila e seleção de candidatos | 1.6.1-01 | 1.5/3/0.5 | 1.63/3.25/0.54 | 1944–1967 | S20–S20 |
| 1.6.2-02 | Implementar fila e elegibilidade | 1.6.2-01 | 1.5/6/0.5 | 1.63/6.50/0.54 | 1967–2022 | S20–S21 |
| 1.6.2-03 * | Verificar seleção e bloqueios | 1.6.2-02, 1.6.1-03 | 1/3/1 | 1.08/3.25/1.08 | 2045–2068 | S21–S21 |
| 1.6.3-01 * | Formalizar contrato de oferta e aceite | 1.6.1-03, 1.6.2-03 | 1.5/3/0.5 | 1.63/3.25/0.54 | 2068–2091 | S21–S21 |
| 1.6.3-02 * | Implementar emissão e ciclo de ofertas | 1.6.3-01 | 1.5/6/0.5 | 1.63/6.50/0.54 | 2091–2144 | S21–S22 |
| 1.6.3-03 * | Implementar aceite e reserva substituta | 1.6.3-02 | 2.5/10/1 | 2.71/10.83/1.08 | 2144–2210 | S22–S23 |
| 1.6.3-04 * | Verificar ofertas e concorrência | 1.6.3-03 | 1/3/1 | 1.08/3.25/1.08 | 2210–2241 | S23–S23 |
| 1.6.4-01 * | Ampliar persistência de otimização | 1.6.1-03, 1.6.2-03, 1.6.3-04 | 1.5/6/0.5 | 1.63/6.50/0.54 | 2241–2284 | S23–S23 |
| 1.6.4-02 * | Integrar agenda, fila e oferta na UI/API | 1.6.4-01 | 1.5/6/0.5 | 1.63/6.50/0.54 | 2284–2324 | S23–S24 |
| 1.6.4-03 * | Implementar indicadores de ocupação | 1.6.4-01, 1.6.4-02 | 1.5/6/0.5 | 1.63/6.50/0.54 | 2324–2364 | S24–S24 |
| 1.6.4-04 * | Homologar incremento de ocupação | 1.6.4-03 | 1/3/1 | 1.08/3.25/1.08 | 2364–2387 | S24–S24 |
| 1.7.1-01 * | Consolidar matriz de conformidade | G05 | 1.5/3/0.5 | 1.63/3.25/0.54 | 2388–2411 | S24–S25 |
| 1.7.1-02 * | Revisar dependências e divergências | 1.7.1-01 | 1/2/0.25 | 1.08/2.17/0.27 | 2411–2443 | S25–S25 |
| 1.7.1-03 * | Validar prontidão para regressão | 1.7.1-02 | 1/3/1 | 1.08/3.25/1.08 | 2443–2466 | S25–S25 |
| 1.7.2-01 * | Executar regressão oficial completa | 1.7.1-03 | 1/3/1 | 1.08/3.25/1.08 | 2466–2489 | S25–S25 |
| 1.7.2-02 * | Tratar falhas e reexecutar verificações | 1.7.2-01 | 2/8/1 | 2.17/8.67/1.08 | 2489–2550 | S25–S26 |
| 1.7.2-03 * | Consolidar resultado da homologação | 1.7.2-02 | 1/3/1 | 1.08/3.25/1.08 | 2550–2581 | S26–S26 |
| 1.7.3-01 * | Gerar artefato versionado | 1.7.2-03 | 1/4/0.5 | 1.08/4.33/0.54 | 2581–2607 | S26–S27 |
| 1.7.3-02 * | Documentar reprodução do laboratório | 1.7.3-01 | 1/3/1 | 1.08/3.25/1.08 | 2607–2630 | S27–S27 |
| 1.7.3-03 * | Verificar artefato em runner limpo | 1.7.3-02 | 1/3/1 | 1.08/3.25/1.08 | 2630–2661 | S27–S27 |
| 1.7.4-01 * | Preparar decisão e transição | 1.7.1-03, 1.7.2-03, 1.7.3-03, 1.1.3-03 | 1.5/3/0.5 | 1.63/3.25/0.54 | 2683–2708 | S27–S28 |
| 1.7.4-02 * | Registrar aceite isolado e encerrar | 1.7.4-01 | 0.5/0.5/0.25 | 0.54/0.54/0.27 | 2708–2722 | S28–S28 |

## Controle e aprovação

Riscos: limites de IA, contratos ambíguos, conflito de merge, CI, políticas indefinidas, isolamento e concorrência, disponibilidade de revisão. Mitigar com PR pequenos, testes contratuais comuns, WIP limitado, rastreabilidade por SHA e gates. Aprovar D0/calendário, responsáveis, capacidade, orçamento, tecnologias da fundação, questões bloqueantes e baseline em G00. Recalibrar O/M/P e janela de revisão após S01. G06 entrega isolada, G07 integração posterior sem prazo. Não alterar runtime.

Glossário: EAP = Estrutura Analítica do Projeto; PERT = estimativa de três pontos; H/A/W = horas humanas/agentes/espera; WIP = trabalho em andamento; CI = integração contínua; SHA = identificador do commit; QST = questão aberta; gate = decisão formal; D0 = início relativo; CPM = caminho crítico.
