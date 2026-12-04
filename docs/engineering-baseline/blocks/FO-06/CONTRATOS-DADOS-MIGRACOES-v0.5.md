# FO-06 — Implementação de contratos, dados e migrações v0.5

As-Designed candidato, derivado de B07/B08/B11 e das revisões v0.3/v0.4. Não altera o escopo. IDs e semântica histórica prevalecem. A lista abaixo é interface lógica, não especificação HTTP final. Sem código ou migrações executados.

## Contratos públicos existentes

| ID CTR-FO-06 | Operação (prefixo scheduling., versão .v1) | Entrada mínima | Resultado e falhas |
|---|---|---|---|
| 001 | listAvailable | serviceId, intervalo, resourceId opcional, contexto confiável | intervalos autorizados; vazio não é erro; DEPENDENCY_UNAVAILABLE |
| 002 | book | customerId, serviceId, resourceId, startInstant, idempotencyKey | bookingId, state, startInstant, endInstant, revision; INVALID_INPUT, FORBIDDEN, NOT_FOUND, SLOT_CONFLICT, DEPENDENCY_UNAVAILABLE, IDEMPOTENCY_MISMATCH |
| 003 | cancel | bookingId, revisão esperada, chave | cancelada; negado, revisão conflitante ou inexistente |
| 004 | reschedule | bookingId, novo instante, revisão, chave | nova revisão ou original preservado |
| 005 | bookingChanged | eventId, version, bookingId, revision, type, occurredAt, correlationId | entrega assíncrona; deduplicar eventId; ordenação pendente |
| 006 | publishConfirmationPolicy | scope, expectedVersion, policy, idempotencyKey | versão publicada; INVALID_INPUT, CONFLICT, FORBIDDEN |
| 007 | recordConfirmationResponse | requestId, bookingRevision, intent, externalEventId, contexto | estado de intenção; STALE_REVISION, FORBIDDEN, EXPIRED; replay seguro |
| 008 | checkIn | bookingId, bookingRevision, idempotencyKey, contexto | AttendanceRecord; FORBIDDEN, INVALID_STATE, STALE_REVISION |
| 009 | classifyAttendance | bookingId, bookingRevision, status, reason, idempotencyKey, contexto | estado e revisão; INVALID_STATE, CONFLICT, FORBIDDEN |
| 010 | getAttendance | bookingId ou filtros, contexto | projeção autorizada de intenção, entrega e presença |
| 011 | attendanceChanged | eventId, bookingId, bookingRevision, status, occurredAt, correlationId | evento assíncrono; deduplicar eventId |
| 012 | publishOptimizationPolicy | scope, expectedVersion, policy, key | version; INVALID_INPUT, FORBIDDEN, CONFLICT |
| 013 | releaseEligibleSlot | bookingId, revision, key, reason | releaseId; NOT_ELIGIBLE, STALE_REVISION, FORBIDDEN, CONFLICT |
| 014 | manageWaitlist | action, entryId?, preference, revision?, key | entry; INVALID_INPUT, FORBIDDEN, CONFLICT |
| 015 | listEligibleCandidates | resourceId, window, scope | candidates + reasons; FORBIDDEN, DEPENDENCY_UNAVAILABLE |
| 016 | issueSlotOffer | entryId, resourceId, interval, expiresAt, key | offer; NOT_ELIGIBLE, CONFLICT, FORBIDDEN |
| 017 | respondSlotOffer | offerId, revision, intent, responseRef, key | result + bookingId se aceito; EXPIRED, STALE_REVISION, CONFLICT, FORBIDDEN |
| 018 | slotOptimizationChanged | eventId, booking/offer refs, state, occurredAt, correlationId | evento assíncrono; deduplicar eventId |

Fonte detalhada: arquivo histórico pp. 40–44 e B08 das revisões vigentes. Nomes normalizados segundo B08 v0.4; não criar segundo contrato para a mesma operação. Tipos primitivos, cardinalidades exatas, schema de erros, escopo de revisão, ordenação de eventos e transporte permanecem para especificação final. O contexto não é credencial enviada pelo consumidor; deriva de adapter confiável. UNKNOWN é observação de transporte, não estado de domínio. Consulta de operação/reconciliação, configuração básica, gestão de recursos e algumas projeções ainda precisam contratos internos explícitos; não atribuir novos IDs antes de reconciliação em F00.

## Propriedade lógica e persistência

| Módulo | Entidades ou artefatos | Limites |
|---|---|---|
| Resource | Resource e vínculos de serviço | referência a profissional/ativo, IAM e catálogo; não duplicar pessoas |
| Availability | AvailabilityRule, AvailabilityException | regras/bloqueios; ocupação via porta de leitura de Booking |
| Booking | Booking, histórico, OperationRecord de comandos de Booking | autoridade da ocupação, revisão, intervalos exclusivos e resultado idempotente |
| Policy | avaliação de BookingPolicy e SlotOptimizationPolicy | política publicada versionada por Configuration; não persistir cópia autoritativa concorrente |
| Configuration | draft e revisões publicadas, ConfirmationPolicy, SlotOptimizationPolicy | validação e publicação atômica; proprietário final de cada parâmetro a reconciliar |
| Reminder | jobs e ConfirmationDispatch | chave lógica única, tentativas, providerMessageRef, erro e atraso; transporte externo FO-01 |
| Confirmation | ConfirmationRequest e ConfirmationResponse | estado efetivo por reserva/revisão; respostas append-only e deduplicadas |
| Attendance | AttendanceRecord, AttendanceHistory | classificação única por revisão, correções auditadas |
| Waitlist | WaitlistEntry, SlotOffer | oferta não bloqueante; aceite vinculado à nova reserva; prioridade determinística |
| Composição transacional | BookingEligibility, SlotReleaseHistory, outbox e registro de operação compartilhado quando necessário | decisão de armazenamento/owner final pendente; liberação e aceite preservam autoridade Booking/Attendance e transação única |

Propriedade aqui é lógica, não obrigação de criar banco/schema por módulo. Tenant possui banco canônico; usar grants e contexto confiável. Projeções de agenda e indicadores são derivadas, não tabelas de autoridade. Instantes UTC e zona da regra explícita; duração inclui preparo/intervalos. Retenção, anonimização e exclusão permanecem decisões globais pendentes.

## Migrações candidatas por meta

| Fase | Mudança | Evidência exigida |
|---|---|---|
| G02 | domínio e fake de persistência com UoW semântica | testes de contrato e falhas determinísticas; não prova SQL |
| G03 | estrutura inicial, regra de disponibilidade, Booking, histórico, operação, outbox | instalação do zero, constraint de exclusão concorrente, idempotência, rollback transacional, restart, replay |
| G04 | entidades de pré-confirmação/dispatch/presença e histórico | migração de base G03 sintética, revisões, callbacks duplicados, corrida de check-in, jobs obsoletos |
| G05 | política de encaixe, fila, ofertas, elegibilidade e liberação | upgrade G04, T6/T7 atômicas, corrida com reserva comum, expiração, proteção, recuperação após timeout |
| G06 | fechamento lab-memory/lab-postgres | artefato, manifestos, evidência de regressão e reprodução |
| G07 | integração real | compatibilidade provedores, segurança, backup/restore, SLO e runbooks aprovados |

IDs de migração serão alocados no repositório de código, vinculados ao pacote e versão. Não criar DDL em documentação antes de confirmar mapeamento ORM/SQL, constraints e autoridade. Nenhuma migração operacional autorizada.

## Fronteiras transacionais

- Consulta e draft: nenhuma ocupação nova. Publicação: versão validada, sem estado parcial.
- Reserva/cancelamento/reagendamento: Booking, histórico, registro idempotente e evento/outbox no mesmo commit. Sem I/O de canal dentro da transação.
- Check-in/classificação: Booking vigente e Attendance serializados conforme revisão; não restaurar ocupação liberada.
- T6 liberação: Booking e Attendance, revisão, tempo, aviso, proteção, intenção e autorização revalidados; histórico/outbox/operação no mesmo commit.
- T7 aceite: prazo, interesse, janela e disponibilidade revalidados; CTR-002 cria a nova reserva; oferta aceita e entrada atendida somente após commit conjunto.
- Se adaptadores não suportarem UoW comum, reavaliar garantia e contrato antes de implementar; não presumir atomicidade distribuída.
- Em timeout, consultar ou repetir a operação com mesma chave e fingerprint sob autoridade atual, sem emitir novo efeito.

## Contratos de provedores externos

FO-02 customer.findById.v1, FO-05 catalog.findService.v1, FO-01 notification.send.v1 e CORE wizard.register.v1 são referências históricas a reconciliar com seus proprietários; não são contratos homologados pelo FO-06. CalendarProviderPort é posterior. Identidade, contexto, autorização, relógio, scheduler, outbox, UoW e telemetria são portas transversais; fake e real compartilham testes de semântica, mas só integração real prova durabilidade, autorização e entrega. Proibir adapter fake em produção.
