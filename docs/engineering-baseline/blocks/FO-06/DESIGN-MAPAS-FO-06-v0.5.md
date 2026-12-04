# FO-06 — Design modular e mapas de propriedade v0.5

As-Designed candidato. Dez vistas existentes; não são novos requisitos ou telas homologadas. Cada desenho é mapa de composição técnica, não mockup final. Shell e componentes globais não pertencem ao domínio. Propriedade visual não equivale a autoridade do dado. Os componentes já registrados são referenciados abaixo; regiões novas sem componente registrado são lacunas explícitas a resolver em F00. Para cada vista preservar estados normal, vazio, loading, erro, sem permissão, conflito e UNKNOWN quando aplicáveis; foco/teclado e mensagens textuais. Backend revalida.

## VIEW-FO-06-001 — Dashboard

Responsável pela composição: Composição do bloco; projeções, não autoridade de dados.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Dashboard"]
  S --> V
  V --> R0["Contexto e período (Shell)"]
  V --> R1["Agenda e ocupação (Booking)"]
  V --> R2["Disponibilidade (Availability)"]
  V --> R3["Confirmações (Confirmation)"]
  V --> R4["Comparecimento (Attendance)"]
  V --> R5["Ocupação recuperada (Waitlist)"]
```

Regra observável: Indicadores exibem denominadores e N/A; sem dados reais simulados como produção.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| Nenhum componente específico registrado | composição | pendente |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.

## VIEW-FO-06-002 — Agenda

Responsável pela composição: Composição do bloco.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Agenda"]
  S --> V
  V --> R0["Filtro de profissional (Resource)"]
  V --> R1["Dia/semana/mês (Booking)"]
  V --> R2["Horários livres/bloqueados (Availability)"]
  V --> R3["Cartões e ações de reserva (Booking)"]
  V --> R4["Intenção (Confirmation)"]
  V --> R5["Chegada (Attendance)"]
  V --> R6["Elegibilidade (Waitlist)"]
```

Regra observável: Agenda diária consolidada: colunas por recurso, linhas por horário; consulta não garante reserva.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| ResourceSelector (UI-FO-06-01-01) | MOD-FO-06-01 | @syndes/fo06-resource-ui |
| AvailabilityGrid (UI-FO-06-02-01) | MOD-FO-06-02 | @syndes/fo06-availability-ui |
| BookingCalendar (UI-FO-06-03-01) | MOD-FO-06-03 | @syndes/fo06-booking-ui |
| BookingCard (UI-FO-06-03-02) | MOD-FO-06-03 | @syndes/fo06-booking-ui |
| RescheduleDialog (UI-FO-06-03-04) | MOD-FO-06-03 | @syndes/fo06-booking-ui |
| ConfirmationBadge (UI-FO-06-07-01) | MOD-FO-06-07 | @syndes/fo06-confirmation-ui |
| AttendanceBadge (UI-FO-06-08-01) | MOD-FO-06-08 | @syndes/fo06-attendance-ui |
| SlotEligibilityBadge (UI-FO-06-09-03) | MOD-FO-06-09 | @syndes/fo06-waitlist-ui |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.

## VIEW-FO-06-003 — Nova reserva

Responsável pela composição: Booking.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Nova reserva"]
  S --> V
  V --> R0["Cliente/serviço (portas FO-02/05)"]
  V --> R1["Seletor profissional (Resource)"]
  V --> R2["Horário (Availability)"]
  V --> R3["Revisão e confirmação (Booking)"]
```

Regra observável: Revalidar disponibilidade, autorização e idempotência; não declarar sucesso antes do commit.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| ResourceSelector (UI-FO-06-01-01) | MOD-FO-06-01 | @syndes/fo06-resource-ui |
| AvailabilityGrid (UI-FO-06-02-01) | MOD-FO-06-02 | @syndes/fo06-availability-ui |
| BookingForm (UI-FO-06-03-03) | MOD-FO-06-03 | @syndes/fo06-booking-ui |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.

## VIEW-FO-06-004 — Detalhe da reserva

Responsável pela composição: Booking.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Detalhe da reserva"]
  S --> V
  V --> R0["Dados da reserva (Booking)"]
  V --> R1["Intenção (Confirmation)"]
  V --> R2["Comparecimento (Attendance)"]
  V --> R3["Condição de encaixe (Waitlist)"]
  V --> R4["Cancelar/reagendar (Booking)"]
  V --> R5["Check-in (Attendance)"]
  V --> R6["Proteger/liberar (Waitlist)"]
```

Regra observável: Estados independentes, revisão vigente e histórico; não reocupar após liberação.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| RescheduleDialog (UI-FO-06-03-04) | MOD-FO-06-03 | @syndes/fo06-booking-ui |
| CancelBookingDialog (UI-FO-06-03-05) | MOD-FO-06-03 | @syndes/fo06-booking-ui |
| BookingDetails (UI-FO-06-03-06) | MOD-FO-06-03 | @syndes/fo06-booking-ui |
| ConfirmationBadge (UI-FO-06-07-01) | MOD-FO-06-07 | @syndes/fo06-confirmation-ui |
| AttendanceBadge (UI-FO-06-08-01) | MOD-FO-06-08 | @syndes/fo06-attendance-ui |
| CheckInAction (UI-FO-06-08-02) | MOD-FO-06-08 | @syndes/fo06-attendance-ui |
| SlotEligibilityBadge (UI-FO-06-09-03) | MOD-FO-06-09 | @syndes/fo06-waitlist-ui |
| ReleaseSlotDialog (UI-FO-06-09-04) | MOD-FO-06-09 | @syndes/fo06-waitlist-ui |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.

## VIEW-FO-06-005 — Recursos e disponibilidade

Responsável pela composição: Composição Resource/Availability.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Recursos e disponibilidade"]
  S --> V
  V --> R0["Lista e edição de recursos (Resource)"]
  V --> R1["Serviços habilitados (Resource/FO-05)"]
  V --> R2["Regras de horários (Availability)"]
  V --> R3["Bloqueios (Availability)"]
```

Regra observável: Validar escopo, duração, horários e revisão; não duplicar cadastro profissional.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| ResourceSelector (UI-FO-06-01-01) | MOD-FO-06-01 | @syndes/fo06-resource-ui |
| ResourceEditor (UI-FO-06-01-02) | MOD-FO-06-01 | @syndes/fo06-resource-ui |
| AvailabilityRulesEditor (UI-FO-06-02-02) | MOD-FO-06-02 | @syndes/fo06-availability-ui |
| BlockEditor (UI-FO-06-02-03) | MOD-FO-06-02 | @syndes/fo06-availability-ui |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.

## VIEW-FO-06-006 — Wizard

Responsável pela composição: Configuration.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Wizard"]
  S --> V
  V --> R0["Contexto e rascunho (Configuration)"]
  V --> R1["Recursos (Resource)"]
  V --> R2["Disponibilidade (Availability)"]
  V --> R3["Parâmetros da política (Configuration; autoridade Policy)"]
  V --> R4["Revisão/publicação (Configuration)"]
```

Regra observável: Sem publicação parcial; falha mantém rascunho; nenhuma autorização exclusivamente visual.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| ResourceSelector (UI-FO-06-01-01) | MOD-FO-06-01 | @syndes/fo06-resource-ui |
| AvailabilityRulesEditor (UI-FO-06-02-02) | MOD-FO-06-02 | @syndes/fo06-availability-ui |
| ConfigurationWizard (UI-FO-06-05-01) | MOD-FO-06-05 | @syndes/fo06-configuration-ui |
| PolicySettingsForm (UI-FO-06-05-02) | MOD-FO-06-05 | @syndes/fo06-configuration-ui |
| PublishConfigurationDialog (UI-FO-06-05-03) | MOD-FO-06-05 | @syndes/fo06-configuration-ui |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.

## VIEW-FO-06-007 — Pré-confirmações

Responsável pela composição: Confirmation.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Pré-confirmações"]
  S --> V
  V --> R0["Filtros e status (Confirmation)"]
  V --> R1["Entrega e tentativa (projeção Reminder)"]
  V --> R2["Intenção e revisão (Confirmation)"]
  V --> R3["Reconciliação (Confirmation/Reminder)"]
```

Regra observável: Não confundir entrega, resposta e presença; resposta antiga não modifica revisão.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| ConfirmationPanel (UI-FO-06-07-02) | MOD-FO-06-07 | @syndes/fo06-confirmation-ui |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.

## VIEW-FO-06-008 — Check-in

Responsável pela composição: Attendance.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Check-in"]
  S --> V
  V --> R0["Consulta de reserva (Booking)"]
  V --> R1["Estado de chegada (Attendance)"]
  V --> R2["Registrar chegada (Attendance)"]
  V --> R3["Classificação/correção (Attendance)"]
```

Regra observável: Correção com motivo e autorização; não registrar presença por confirmação.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| CheckInAction (UI-FO-06-08-02) | MOD-FO-06-08 | @syndes/fo06-attendance-ui |
| AttendancePanel (UI-FO-06-08-03) | MOD-FO-06-08 | @syndes/fo06-attendance-ui |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.

## VIEW-FO-06-009 — Fila e encaixe

Responsável pela composição: Waitlist.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Fila e encaixe"]
  S --> V
  V --> R0["Fila e filtros (Waitlist)"]
  V --> R1["Janela residual (Waitlist; Availability)"]
  V --> R2["Proteção/liberação (Waitlist; Booking/Attendance)"]
  V --> R3["Oferta e resposta (Waitlist)"]
```

Regra observável: Oferta não reserva; revalidar no aceite por CTR-002; estados expirado/conflito/UNKNOWN.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| WaitlistPanel (UI-FO-06-09-01) | MOD-FO-06-09 | @syndes/fo06-waitlist-ui |
| SlotOfferDialog (UI-FO-06-09-02) | MOD-FO-06-09 | @syndes/fo06-waitlist-ui |
| SlotEligibilityBadge (UI-FO-06-09-03) | MOD-FO-06-09 | @syndes/fo06-waitlist-ui |
| ReleaseSlotDialog (UI-FO-06-09-04) | MOD-FO-06-09 | @syndes/fo06-waitlist-ui |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.

## VIEW-FO-06-010 — Indicadores

Responsável pela composição: Composição de projeções.

```mermaid
flowchart TB
  S["Shell / contexto autorizado"]
  V["Indicadores"]
  S --> V
  V --> R0["Período e filtros (Shell/composição)"]
  V --> R1["Ocupação (Booking)"]
  V --> R2["Confirmações (Confirmation)"]
  V --> R3["Comparecimento (Attendance)"]
  V --> R4["Encaixes e tempo recuperado (Waitlist)"]
```

Regra observável: Só efeitos confirmados; denominadores explícitos, não classificados separados; sem receita presumida.

| Componente registrado | Proprietário | Pacote |
|---|---|---|
| Nenhum componente específico registrado | composição | pendente |

Verificar em F00 a correspondência de todas as regiões a componentes registrados, contratos, estados específicos, design visual, testes e símbolos reais. Componentes de projeção/dashboard e indicadores ainda requerem definição; não ocultar sob Shell. Nenhuma homologação visual declarada.
