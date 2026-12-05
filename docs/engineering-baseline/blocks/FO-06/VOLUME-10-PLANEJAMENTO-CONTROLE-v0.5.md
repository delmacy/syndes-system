# FO-06 — Volume 10: Planejamento e Controle

Planejamento candidato por incrementos, subordinado às metas e gates vigentes. Não determina datas ou duração; capacidade, responsáveis e execução exigem confirmação. São 29 pacotes EAP e 98 tarefas únicas, das quais 97 discretas e uma recorrente. O G00 permanece pendente e G07 está fora da EAP inicial. As alocações de impacto não equivalem a responsabilidade de execução.

## SPR-FO-06-01 — Baseline e controles
Meta M01; gate G00; estado PLANNED.

- [ ] 1.1.1-01 — Reconciliar a especificação vigente
- [ ] 1.1.1-02 — Dispor questões abertas e fronteiras
- [ ] 1.1.1-03 — Registrar aprovação do recorte
- [ ] 1.1.2-01 — Revisar e aprovar EAP e catálogo de tasks
- [ ] 1.1.2-02 — Definir premissas de execução
- [ ] 1.1.2-03 — Estimar e estabelecer baseline executiva
- [ ] 1.1.3-01 — Instalar controles de projeto

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-02 — Estrutura e contratos
Meta M02; gate sem gate terminal neste incremento; estado PLANNED.

- [ ] 1.2.1-01 — Criar estrutura limpa do projeto
- [ ] 1.2.1-02 — Configurar build e ambientes
- [ ] 1.2.1-03 — Criar pipeline inicial de CI
- [ ] 1.2.2-01 — Especificar contexto e autoridade
- [ ] 1.2.2-02 — Especificar erros e serviços transversais
- [ ] 1.2.2-03 — Especificar persistência e eventos
- [ ] 1.2.2-04 — Revisar portas externas mínimas

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-03 — Simuladores, shell e harness
Meta M02; gate G01; estado PLANNED.

- [ ] 1.2.3-01 — Implementar fake de contexto e IAM
- [ ] 1.2.3-02 — Implementar fakes de CRM e catálogo
- [ ] 1.2.3-03 — Implementar fake de comunicação e eventos
- [ ] 1.2.3-04 — Implementar fakes transversais com estado
- [ ] 1.2.3-05 — Verificar simuladores contra contratos
- [ ] 1.2.4-01 — Montar composition root e perfis
- [ ] 1.2.4-02 — Construir Shell de laboratório
- [ ] 1.2.4-03 — Executar prova vertical de integração
- [ ] 1.2.5-01 — Configurar harness unitário e de componente
- [ ] 1.2.5-02 — Configurar harness HTTP e browser
- [ ] 1.2.5-03 — Integrar evidências ao CI e aceitar fundação

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-04 — Resource, Policy e Availability
Meta M03; gate sem gate terminal neste incremento; estado PLANNED.

- [ ] 1.3.1-01 — Formalizar fronteira Resource
- [ ] 1.3.1-02 — Implementar Resource e persistência em memória
- [ ] 1.3.1-03 — Verificar Resource e publicar interface
- [ ] 1.3.3-01 — Formalizar contratos Policy/Configuration
- [ ] 1.3.2-01 — Formalizar contrato de disponibilidade
- [ ] 1.3.3-02 — Implementar regras de política vigentes
- [ ] 1.3.3-03 — Implementar draft, validação e publicação
- [ ] 1.3.2-02 — Implementar cálculo de horários
- [ ] 1.3.2-03 — Expor consulta e verificar Availability
- [ ] 1.3.3-04 — Verificar wizard e configuração

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-05 — Booking e jornadas
Meta M03; gate G02; estado PLANNED.

- [ ] 1.3.4-01 — Formalizar contrato e invariantes Booking
- [ ] 1.3.4-02 — Implementar criação e exclusividade
- [ ] 1.3.4-03 — Implementar cancelamento e reagendamento
- [ ] 1.3.4-04 — Implementar consulta e recuperação de operação
- [ ] 1.3.4-05 — Verificar Booking no perfil em memória
- [ ] 1.3.5-01 — Compor APIs reais da agenda
- [ ] 1.3.5-02 — Construir Agenda e detalhe da reserva
- [ ] 1.3.5-03 — Construir wizard e jornadas essenciais
- [ ] 1.3.5-04 — Homologar incremento essencial

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-06 — Schema e persistência
Meta M04; gate sem gate terminal neste incremento; estado PLANNED.

- [ ] 1.4.1-01 — Decidir mapeamento PostgreSQL e ORM
- [ ] 1.4.1-02 — Criar esquema e migrações iniciais
- [ ] 1.4.1-03 — Verificar esquema do zero
- [ ] 1.4.2-01 — Implementar repositories SQL
- [ ] 1.4.2-02 — Implementar Unit of Work e concorrência
- [ ] 1.4.2-03 — Executar suíte comum e testes SQL

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-07 — Idempotência, outbox e regressão
Meta M04; gate G03; estado PLANNED.

- [ ] 1.4.3-01 — Persistir registro idempotente
- [ ] 1.4.3-02 — Persistir outbox e histórico atômicos
- [ ] 1.4.3-03 — Verificar perda de resposta e recuperação
- [ ] 1.4.4-01 — Configurar perfil lab-postgres no CI
- [ ] 1.4.4-02 — Reexecutar contrato, API e regressão
- [ ] 1.4.4-03 — Homologar substituição da persistência

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-08 — Reminder e Confirmation
Meta M05; gate sem gate terminal neste incremento; estado PLANNED.

- [ ] 1.5.1-01 — Formalizar fronteira temporal e dispatch
- [ ] 1.5.1-02 — Implementar programação e revalidação
- [ ] 1.5.1-03 — Implementar dispatch e reconciliação
- [ ] 1.5.1-04 — Verificar Reminder nos perfis
- [ ] 1.5.2-01 — Formalizar contrato de pré-confirmação
- [ ] 1.5.2-02 — Implementar solicitação e resposta
- [ ] 1.5.2-03 — Integrar Reminder e Booking
- [ ] 1.5.2-04 — Verificar Confirmation

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-09 — Attendance e integração
Meta M05; gate G04; estado PLANNED.

- [ ] 1.5.3-01 — Formalizar contrato de comparecimento
- [ ] 1.5.3-02 — Implementar chegada e classificação
- [ ] 1.5.3-03 — Implementar consultas de comparecimento
- [ ] 1.5.3-04 — Verificar Attendance
- [ ] 1.5.4-01 — Ampliar persistência e adapters
- [ ] 1.5.4-02 — Integrar API, agenda e wizard
- [ ] 1.5.4-03 — Homologar incremento de comparecimento

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-10 — Liberação e fila
Meta M06; gate sem gate terminal neste incremento; estado PLANNED.

- [ ] 1.6.1-01 — Formalizar liberação e política de encaixe
- [ ] 1.6.1-02 — Implementar elegibilidade e liberação
- [ ] 1.6.1-03 — Verificar proteção e corrida de chegada
- [ ] 1.6.2-01 — Formalizar fila e seleção de candidatos
- [ ] 1.6.2-02 — Implementar fila e elegibilidade
- [ ] 1.6.2-03 — Verificar seleção e bloqueios

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-11 — Oferta, aceite e indicadores
Meta M06; gate G05; estado PLANNED.

- [ ] 1.6.3-01 — Formalizar contrato de oferta e aceite
- [ ] 1.6.3-02 — Implementar emissão e ciclo de ofertas
- [ ] 1.6.3-03 — Implementar aceite e reserva substituta
- [ ] 1.6.3-04 — Verificar ofertas e concorrência
- [ ] 1.6.4-01 — Ampliar persistência de otimização
- [ ] 1.6.4-02 — Integrar agenda, fila e oferta na UI/API
- [ ] 1.6.4-03 — Implementar indicadores de ocupação
- [ ] 1.6.4-04 — Homologar incremento de ocupação

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-12 — Prontidão e regressão
Meta M07; gate sem gate terminal neste incremento; estado PLANNED.

- [ ] 1.7.1-01 — Consolidar matriz de conformidade
- [ ] 1.7.1-02 — Revisar dependências e divergências
- [ ] 1.7.1-03 — Validar prontidão para regressão
- [ ] 1.7.2-01 — Executar regressão oficial completa
- [ ] 1.7.2-02 — Tratar falhas e reexecutar verificações
- [ ] 1.7.2-03 — Consolidar resultado da homologação

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## SPR-FO-06-13 — Artefato e aceite isolado
Meta M07; gate G06; estado PLANNED.

- [ ] 1.7.3-01 — Gerar artefato versionado
- [ ] 1.7.3-02 — Documentar reprodução do laboratório
- [ ] 1.7.3-03 — Verificar artefato em runner limpo
- [ ] 1.1.3-03 — Reconciliar e encerrar controles
- [ ] 1.7.4-01 — Preparar decisão e transição
- [ ] 1.7.4-02 — Registrar aceite isolado e encerrar

Controle transversal: 1.1.3-02 após instalação em 1.1.3-01. Fechamento somente por evidência. Registrar dificuldades, ações, pendências transportadas e decisão.

## Controle contínuo
Registrar por iteração: datas planejadas/reais, estados de tasks, responsável, dificuldade, ação corretiva, evidência, SHA, esforço, bloqueio, tokens/custo e aceite. Imprimir checklist de planejamento e registrar revisão/retrospectiva a cada ciclo. Preservar histórico, sem sobrescrever a baseline. A matriz de metas é fonte de execução; o plano de sprints é alocação candidata. Gate não é automaticamente aceito pelo término do sprint.

O [registro contínuo de iterações](REGISTRO-ITERACOES-FO-06-v0.5.csv) inicia sem eventos reais. Acrescentar registros com identificador de sprint e iteração, preservar evidências e reconciliar com a matriz canônica. Nenhuma execução presumida.
