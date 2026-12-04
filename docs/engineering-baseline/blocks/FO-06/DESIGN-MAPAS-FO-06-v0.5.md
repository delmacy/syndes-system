# FO-06 — Design modular, propriedade e composição v0.5

As-Designed candidato. Fonte geométrica: [DESIGN-REGIOES-v0.5.json](DESIGN-REGIOES-v0.5.json), uma única definição gera visão de usuário e mapa técnico. 10 vistas, 42 regiões, 56 componentes de engenharia no total (incluindo nove componentes visuais explicitados na revisão). Os mockups não são aprovação estética final nem execução. Cada ID de UI conserva owner e pacote, mesmo quando uma região contém mais de um módulo. Shell é externo. As responsabilidades, props, estados, contratos e testes por componente estão em [DETALHAMENTO-COMPONENTES](DETALHAMENTO-COMPONENTES-v0.5.json). Usar front-shared para primitivas, tokens semânticos e temas; UI não substitui autorização. Normal, vazio, loading, erro, conflito, UNKNOWN e sem permissão quando aplicáveis. Foco, teclado e mensagens textuais. Projeções não são autoridades de dados.

## VIEW-FO-06-001 — Dashboard
<!-- DESIGN: id=VIEW-FO-06-001; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-001-usuario.svg; ownership=assets/svg/views/view-fo-06-001-propriedade.svg -->

Composição: UI-FO-06-COMP-02.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-01-01 — Contexto e filtros | SchedulingScopeFilters (UI-FO-06-COMP-01) | @syndes/fo06-ui |
| REG-01-02 — Agenda e ocupação | OccupancySummary (UI-FO-06-03-07) | @syndes/fo06-booking-ui |
| REG-01-03 — Disponibilidade | AvailabilitySummary (UI-FO-06-02-04) | @syndes/fo06-availability-ui |
| REG-01-04 — Confirmações | ConfirmationSummary (UI-FO-06-07-03) | @syndes/fo06-confirmation-ui |
| REG-01-05 — Comparecimento | AttendanceSummary (UI-FO-06-08-04) | @syndes/fo06-attendance-ui |
| REG-01-06 — Ocupação recuperada | RecoveredOccupancySummary (UI-FO-06-09-05) | @syndes/fo06-waitlist-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## VIEW-FO-06-002 — Agenda
<!-- DESIGN: id=VIEW-FO-06-002; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-002-usuario.svg; ownership=assets/svg/views/view-fo-06-002-propriedade.svg -->

Composição estática FO-06 / Workspace.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-02-01 — Período e profissional | SchedulingScopeFilters (UI-FO-06-COMP-01); ResourceSelector (UI-FO-06-01-01) | @syndes/fo06-ui; @syndes/fo06-resource-ui |
| REG-02-02 — Calendário e intervalos | BookingCalendar (UI-FO-06-03-01); AvailabilityGrid (UI-FO-06-02-01); BookingCard (UI-FO-06-03-02) | @syndes/fo06-booking-ui; @syndes/fo06-availability-ui |
| REG-02-03 — Estados independentes | ConfirmationBadge (UI-FO-06-07-01); AttendanceBadge (UI-FO-06-08-01); SlotEligibilityBadge (UI-FO-06-09-03) | @syndes/fo06-confirmation-ui; @syndes/fo06-attendance-ui; @syndes/fo06-waitlist-ui |
| REG-02-04 — Reagendar | RescheduleDialog (UI-FO-06-03-04) | @syndes/fo06-booking-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## VIEW-FO-06-003 — Nova reserva
<!-- DESIGN: id=VIEW-FO-06-003; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-003-usuario.svg; ownership=assets/svg/views/view-fo-06-003-propriedade.svg -->

Composição estática FO-06 / Workspace.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-03-01 — Consumidor e serviço | BookingPartyFields (UI-FO-06-03-08) | @syndes/fo06-booking-ui |
| REG-03-02 — Profissional | ResourceSelector (UI-FO-06-01-01) | @syndes/fo06-resource-ui |
| REG-03-03 — Horários disponíveis | AvailabilityGrid (UI-FO-06-02-01) | @syndes/fo06-availability-ui |
| REG-03-04 — Revisão e confirmação | BookingForm (UI-FO-06-03-03) | @syndes/fo06-booking-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## VIEW-FO-06-004 — Detalhe da reserva
<!-- DESIGN: id=VIEW-FO-06-004; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-004-usuario.svg; ownership=assets/svg/views/view-fo-06-004-propriedade.svg -->

Composição estática FO-06 / Workspace.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-04-01 — Reserva e histórico | BookingDetails (UI-FO-06-03-06) | @syndes/fo06-booking-ui |
| REG-04-02 — Intenção | ConfirmationBadge (UI-FO-06-07-01) | @syndes/fo06-confirmation-ui |
| REG-04-03 — Presença | AttendanceBadge (UI-FO-06-08-01) | @syndes/fo06-attendance-ui |
| REG-04-04 — Elegibilidade | SlotEligibilityBadge (UI-FO-06-09-03) | @syndes/fo06-waitlist-ui |
| REG-04-05 — Cancelar / reagendar | CancelBookingDialog (UI-FO-06-03-05); RescheduleDialog (UI-FO-06-03-04) | @syndes/fo06-booking-ui |
| REG-04-06 — Chegada / liberação | CheckInAction (UI-FO-06-08-02); ReleaseSlotDialog (UI-FO-06-09-04) | @syndes/fo06-attendance-ui; @syndes/fo06-waitlist-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## VIEW-FO-06-005 — Recursos e disponibilidade
<!-- DESIGN: id=VIEW-FO-06-005; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-005-usuario.svg; ownership=assets/svg/views/view-fo-06-005-propriedade.svg -->

Composição estática FO-06 / Workspace.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-05-01 — Recursos e serviços | ResourceSelector (UI-FO-06-01-01); ResourceEditor (UI-FO-06-01-02) | @syndes/fo06-resource-ui |
| REG-05-02 — Regras de horários | AvailabilityRulesEditor (UI-FO-06-02-02) | @syndes/fo06-availability-ui |
| REG-05-03 — Bloqueios | BlockEditor (UI-FO-06-02-03) | @syndes/fo06-availability-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## VIEW-FO-06-006 — Wizard
<!-- DESIGN: id=VIEW-FO-06-006; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-006-usuario.svg; ownership=assets/svg/views/view-fo-06-006-propriedade.svg -->

Composição estática FO-06 / Workspace.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-06-01 — Etapas e rascunho | ConfigurationWizard (UI-FO-06-05-01) | @syndes/fo06-configuration-ui |
| REG-06-02 — Recursos | ResourceSelector (UI-FO-06-01-01) | @syndes/fo06-resource-ui |
| REG-06-03 — Disponibilidade | AvailabilityRulesEditor (UI-FO-06-02-02) | @syndes/fo06-availability-ui |
| REG-06-04 — Políticas | PolicySettingsForm (UI-FO-06-05-02) | @syndes/fo06-configuration-ui |
| REG-06-05 — Revisar e publicar | PublishConfigurationDialog (UI-FO-06-05-03) | @syndes/fo06-configuration-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## VIEW-FO-06-007 — Pré-confirmações
<!-- DESIGN: id=VIEW-FO-06-007; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-007-usuario.svg; ownership=assets/svg/views/view-fo-06-007-propriedade.svg -->

Composição estática FO-06 / Workspace.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-07-01 — Filtros autorizados | SchedulingScopeFilters (UI-FO-06-COMP-01) | @syndes/fo06-ui |
| REG-07-02 — Solicitações / intenção / entrega / reconciliação | ConfirmationPanel (UI-FO-06-07-02) | @syndes/fo06-confirmation-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## VIEW-FO-06-008 — Check-in
<!-- DESIGN: id=VIEW-FO-06-008; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-008-usuario.svg; ownership=assets/svg/views/view-fo-06-008-propriedade.svg -->

Composição estática FO-06 / Workspace.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-08-01 — Filtros e consulta de reserva | SchedulingScopeFilters (UI-FO-06-COMP-01); BookingLookup (UI-FO-06-03-09) | @syndes/fo06-ui; @syndes/fo06-booking-ui |
| REG-08-02 — Registrar chegada | CheckInAction (UI-FO-06-08-02) | @syndes/fo06-attendance-ui |
| REG-08-03 — Classificação e correção | AttendancePanel (UI-FO-06-08-03) | @syndes/fo06-attendance-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## VIEW-FO-06-009 — Fila e encaixe
<!-- DESIGN: id=VIEW-FO-06-009; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-009-usuario.svg; ownership=assets/svg/views/view-fo-06-009-propriedade.svg -->

Composição estática FO-06 / Workspace.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-09-01 — Filtros | SchedulingScopeFilters (UI-FO-06-COMP-01) | @syndes/fo06-ui |
| REG-09-02 — Fila, janela, seleção | WaitlistPanel (UI-FO-06-09-01) | @syndes/fo06-waitlist-ui |
| REG-09-03 — Condição e liberação | SlotEligibilityBadge (UI-FO-06-09-03); ReleaseSlotDialog (UI-FO-06-09-04) | @syndes/fo06-waitlist-ui |
| REG-09-04 — Oferta e resposta | SlotOfferDialog (UI-FO-06-09-02) | @syndes/fo06-waitlist-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## VIEW-FO-06-010 — Indicadores
<!-- DESIGN: id=VIEW-FO-06-010; mode=editorial; output=svg; source=DESIGN-REGIOES-v0.5.json; asset=assets/svg/views/view-fo-06-010-usuario.svg; ownership=assets/svg/views/view-fo-06-010-propriedade.svg -->

Composição: UI-FO-06-COMP-02.

| Região | Elementos proprietários | Pacotes |
|---|---|---|
| REG-10-01 — Período e filtros | SchedulingScopeFilters (UI-FO-06-COMP-01) | @syndes/fo06-ui |
| REG-10-02 — Ocupação | OccupancySummary (UI-FO-06-03-07) | @syndes/fo06-booking-ui |
| REG-10-03 — Confirmações | ConfirmationSummary (UI-FO-06-07-03) | @syndes/fo06-confirmation-ui |
| REG-10-04 — Comparecimento | AttendanceSummary (UI-FO-06-08-04) | @syndes/fo06-attendance-ui |
| REG-10-05 — Encaixes e tempo recuperado | RecoveredOccupancySummary (UI-FO-06-09-05) | @syndes/fo06-waitlist-ui |

A renderização dos dois mapas deriva das coordenadas registradas. Revalidar a semântica e a responsividade em F00; testes visuais de aplicação após implementação.

## Regras de composição
Agenda consolidada: colunas por recurso, linhas por horário no modo diário; reserva única, disponibilidade não garante ocupação. Wizard publica somente revisão autorizada e válida. Intenção, entrega, presença e condição de encaixe independentes. Oferta não ocupa, aceite exige commit. Indicadores: filtros e denominadores explícitos, N/A quando aplicável, sem dupla contagem ou receita inferida. Nenhuma tela exige criação de outro frontend. A versão final dos desenhos e fontes editáveis históricas permanece pendente.
