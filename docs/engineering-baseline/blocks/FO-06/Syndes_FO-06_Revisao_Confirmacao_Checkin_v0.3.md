# FO-06 — Revisão de engenharia v0.3.0
Data: 30/11/2026. Estado: escopo funcional autorizado; especificação detalhada em revisão.
Base: Syndes_FO-06_Especificacao_Engenharia_v0.2.pdf. V00-STD-001 e V00-STD-002 inalterados. Este caderno prevalece nos pontos expressamente alterados; o restante do texto-base mantém validade como proposta. Não comprova implementação.

## B01 — Negócio, escopo e capacidades
Evolução aprovada de escopo: confirmação antecipada, check-in efetivo e controle de comparecimento. A pré-confirmação não é uma nova reserva e não comprova presença física.

### Alterações sobre o texto-base

O recorte passa a incluir as capacidades abaixo. FO-01 continua opcional para criar e administrar reservas, mas é dependência obrigatória da confirmação automatizada por canal externo quando essa função estiver habilitada. Sem canal operacional, o gestor/operador pode consultar a pendência e registrar resposta por meio autorizado. O portal público continua fora do recorte.

| ID | Capacidade e resultado | Alocação |
| --- | --- | --- |
| CAP-FO-06-006 | Solicitar e registrar confirmação antecipada de comparecimento para a revisão atual da reserva. | RF-010–012, 015 / MOD-06, 07 |
| CAP-FO-06-007 | Registrar chegada real mediante check-in de ator autorizado. | RF-013 / MOD-08 |
| CAP-FO-06-008 | Registrar comparecimento ou ausência e consultar indicadores operacionais. | RF-014, 016 / MOD-08 |

### Atores e fronteiras

| Ator / bloco | Responsabilidade |
| --- | --- |
| Consumidor | Confirmar intenção, solicitar cancelamento ou reagendamento pelo canal autorizado. |
| Operador | Consultar pendências, registrar check-in, tratar respostas e corrigir classificações conforme autoridade. |
| Gestor | Publicar política de envio, acompanhar indicadores e autorizar regras de encerramento. |
| FO-06 | Proprietário da confirmação, presença, regras e agenda; não duplica mensagens nem cadastro do cliente. |
| FO-01 / FO-03 / FO-04 | Comunicação, contexto de atendimento, tratamento determinístico ou IA/humano; nenhuma gravação direta nas entidades de agenda. |

Ficam preservadas as exclusões da v0.2: pagamentos, fila de espera, recorrência, capacidade coletiva, multi-recurso e calendário externo autoritativo. A chegada não equivale à execução completa do serviço.

## B02 — Processos, regras e estados
As dimensões reserva, confirmação antecipada e comparecimento são independentes. O estado CONFIRMADA do texto-base continua significando reserva efetivamente registrada; não significa intenção de comparecer.

| Dimensão | Estados e transições propostas |
| --- | --- |
| Reserva | CONFIRMADA → CANCELADA; CONFIRMADA → REALIZADA somente após registro autorizado de conclusão, se habilitado; reagendar mantém ID e incrementa revisão. |
| Pré-confirmação | NAO_SOLICITADA → PENDENTE → CONFIRMADA / RECUSADA / EXPIRADA. Uma nova revisão reinicia em NAO_SOLICITADA; evidências anteriores permanecem. |
| Comparecimento | AGUARDANDO → PRESENTE ou AUSENTE. Correção exige motivo, autoridade e trilha; canceladas ficam fora do cálculo. |

### Regras adicionais (IDs preservam RN-001 a 007)

| ID | Regra |
| --- | --- |
| RN-FO-06-008 | Política de envio habilitada e versionada; dia anterior, mesmo dia ou antecedência relativa. Nunca disparar solicitação em horário igual/posterior ao início. |
| RN-FO-06-009 | Só confirmar a revisão vigente, para consumidor/representante identificado; resposta antiga não modifica a reserva atual. |
| RN-FO-06-010 | Sem resposta, falha de entrega ou expiração: manter reserva por padrão; não marcar ausência. |
| RN-FO-06-011 | Reagendar invalida solicitação e confirmações anteriores; cancelar suprime futuros disparos. Não apagar evidências. |
| RN-FO-06-012 | Recusar, reagendar ou cancelar são intenções; somente o comando autorizado de cancelamento/reagendamento altera a reserva. |
| RN-FO-06-013 | Check-in registra chegada, instante e ator. Ausência somente após janela de tolerância e avaliação da política, sem check-in vigente. |
| RN-FO-06-014 | Reenvio/duplicação não gera nova confirmação nem nova presença; correções são auditadas. |

### Invariantes

INV-FO-06-006: confirmação válida pertence à revisão atual. INV-007: cancelamento não é inferido de silêncio. INV-008: presença e ausência mutuamente exclusivas por revisão. INV-009: cada disparo lógico tem chave única; eventos duplicados não multiplicam efeitos. INV-010: nenhum check-in/alteração sem autoridade vigente. IDs INV abreviados neste parágrafo pertencem ao FO-06.

## B03 — Requisitos funcionais
Complemento aos RF-001–009. RF-009 (lembretes) permanece distinto de pedido de confirmação interativa. Os requisitos abaixo são novos, com critérios observáveis.

| Identificador | Requisito | Critério de aceite |
| --- | --- | --- |
| RF-FO-06-010 | Configurar política de pré-confirmação e janela de resposta por escopo autorizado. | Publica versão válida; horários incoerentes não são aceitos. |
| RF-FO-06-011 | Programar e disparar pedidos de confirmação pelos canais habilitados. | Cada janela elegível gera uma tentativa lógica rastreável; reserva cancelada ou revisão obsoleta não gera novo envio. |
| RF-FO-06-012 | Registrar resposta vinculada à revisão da reserva e processar intenção. | Confirmação válida é registrada uma vez; recusa/reagendamento/cancelamento segue fluxo autorizado; resposta antiga é rejeitada ou tratada pelo operador. |
| RF-FO-06-013 | Registrar check-in efetivo com instante, ator e revisão. | Check-in autorizado registra PRESENTE; duplicação retorna resultado existente; pré-confirmação não registra presença. |
| RF-FO-06-014 | Registrar ausência e permitir correção autorizada de presença/ausência. | Sem resposta não vira ausência; após tolerância, sem presença e conforme política, registrar ausência com evidência; correção tem motivo. |
| RF-FO-06-015 | Consultar estado de confirmação, entrega e recuperação. | Distingue pendência, confirmação, recusa, expiração e falha de entrega; identifica revisão. |
| RF-FO-06-016 | Consultar comparecimento e indicadores por período e escopo. | Mostra denominadores e filtros; cancelamentos não entram como faltas; casos não classificados permanecem visíveis. |

### Critérios de aceite transversais

AC-FO-06-002: reserva às 15h, regra de envio às 10h do mesmo dia; sistema planeja 10h na zona local e não envia novamente se a política restringe a pendentes e já há confirmação. AC-003: mensagem de revisão anterior não modifica revisão atual. AC-004: falha/timeout de mensagem não desfaz reserva. AC-005: confirmação não é check-in; ausência só após janela válida. AC-006: repetição de resposta/check-in não duplica evidência de negócio.

## B04 — Requisitos não funcionais
Os RNF de segurança, consistência, confiabilidade, observabilidade e usabilidade anteriores são ampliados às novas operações; não se altera a estrutura do volume.

| ID / aspecto | Obrigação e verificação |
| --- | --- |
| RNF-FO-06-SEC-001 (ext.) | Isolar tenant e contexto, verificar identidade do remetente e vínculo com consumidor/revisão. Testar resposta, check-in e consulta cruzados. |
| RNF-FO-06-REL-001 (ext.) | Repetir evento recebido, job ou comando não duplica efeito lógico. Testar concorrência e repetição da chave. Entrega física exatamente uma vez não é garantida por provedor sem suporte. |
| RNF-FO-06-OBS-001 (ext.) | Rastrear política, revisão, solicitação, tentativa, resposta, check-in e correção por correlação, sem registrar conteúdo pessoal desnecessário. |
| RNF-FO-06-USA-001 (ext.) | Fluxo de resposta simples; tela de agenda diferencia estados por texto e ícone, não só por cor; check-in operável por teclado. |
| RNF-FO-06-TIM-001 (novo) | Disparo elegível respeita zona, antecedência e limite de envio; registrar atraso ou supressão. Meta de atraso máximo e cadência a aprovar, não presumida. |
| RNF-FO-06-PRV-001 (novo) | Minimizar informações no canal externo e no log; mensagem não revela diagnóstico, especialidade sensível ou dados desnecessários. Respeitar consentimentos/permissões e política de retenção aplicável. |

### Riscos específicos

Resposta atribuída ao consumidor errado; mensagem enviada após reagendamento/cancelamento; reenvio duplicado após timeout; classificação de ausência indevida; divulgação de informação sensível. Controles: token/identificador opaco vinculado à revisão e canal, validação de ator e contexto, fence de revisão antes do envio, deduplicação de eventos, reconciliação de entrega e correção auditada.

Os limites de horário permitido, atraso máximo, tolerância de chegada, retenção e recuperação ainda requerem aprovação do negócio e da operação. Nenhum SLA de entrega é presumido.

## B05 — Jornadas, decisões e exceções
Novos casos de uso: UC-FO-06-006 (solicitar e registrar pré-confirmação), UC-007 (check-in), UC-008 (classificar comparecimento/ausência). UC-002/003/004/005 são estendidos. Prefixo FO-06 omitido em referências locais abreviadas.

### Stage Assembly — UC-006: solicitação e resposta

| Etapa | Ator / ação | Resultado e desvio |
| --- | --- | --- |
| SG-FO-06-061 | Sistema: após reserva ou revisão confirmada, avaliar política. | Cria disparos elegíveis; sem política/canal, sinaliza não habilitado. |
| SG-FO-06-062 | Worker: no instante devido, revalidar revisão, estado, canal e janela. | Enfileira envio ou suprime, com motivo. |
| SG-FO-06-063 | FO-01: enviar e observar status da entrega. | Aceite de envio não é confirmação do consumidor; falha/UNKNOWN vai a reconciliação. |
| SG-FO-06-064 | Consumidor: confirmar, pedir reagendamento/cancelamento ou recusar. | Resposta autenticada/vinculada; duplicada recupera resultado; antiga não altera estado. |
| SG-FO-06-065 | FO-06: persistir intenção e evidência. | Confirmar/recusar pré-confirmação; solicitações seguem UC-002/003 conforme política. |
| SG-FO-06-066 | Sistema: prazo expirado sem resposta. | EXPIRADA; reserva mantida e pendência visível. |

### DEC-FO-06-002 — Elegibilidade do disparo

| Guarda em ordem de precedência | Resultado |
| --- | --- |
| Reserva não ativa / revisão não vigente | Suprimir e registrar motivo. |
| Política desabilitada, janela vencida, horário proibido | Suprimir; não enviar depois do início. |
| Confirmada e regra somente pendentes | Suprimir reforço. |
| Canal indisponível ou envio de resultado incerto | Registrar falha ou UNKNOWN; reconciliar conforme contrato. |
| Elegível e janela atingida | Criar tentativa lógica idempotente, entregar via FO-01. |

Montagem registra etapas efetivadas, Script registra alternativas, Eventos técnicos guarda tentativas e respostas. A mensagem só é enviada após a revalidação; se já estiver em trânsito, não há garantia de recolhimento, e respostas à revisão antiga são rejeitadas.

## B05 — Jornadas, decisões e exceções — continuação
UC-007 e UC-008 complementam a jornada de atendimento. O controle de comparecimento não altera a reserva por si só.

| Etapa | Ação | Resultado / condição |
| --- | --- | --- |
| SG-FO-06-071 | Operador localiza reserva e revisão. | Autoridade e estado atual verificados. |
| SG-FO-06-072 | Aciona Registrar chegada. | Comando explícito, validação e registro atômico; sem presença implícita. |
| SG-FO-06-073 | Sistema apresenta confirmação. | PRESENTE e instante; duplicação não cria novo check-in. |
| SG-FO-06-081 | Operador/sistema avalia janela de tolerância. | Se cancelada, exclui; se presente, mantém; se janela aberta, aguarda. |
| SG-FO-06-082 | Classificar ausência conforme política. | AUSENTE só se elegível e sem check-in. Corrigir mediante autoridade e motivo. |

### Catálogo de novas exceções

| ID | Evento / tratamento |
| --- | --- |
| EC-FO-06-010 | Falha de entrega: registrar; reenvio permitido apenas dentro da janela, sem cancelar reserva. |
| EC-FO-06-011 | Resposta duplicada / webhook repetido: deduplicar, recuperar resultado anterior. |
| EC-FO-06-012 | Resposta a revisão antiga ou cancelada: não alterar revisão atual; informar/encaminhar para humano. |
| EC-FO-06-013 | Timeout após efeito: estado observado UNKNOWN; reconciliar mesma chave, nunca criar nova intenção. |
| EC-FO-06-014 | Check-in duplicado, concorrente ou com ausência concorrente: serializar revisão/estado; corrigir via ação autorizada. |
| EC-FO-06-015 | Silêncio ou expiração: manter reserva; não classificar no-show antecipadamente. |
| EC-FO-06-016 | Agendamento muito próximo, janela local inválida ou perdida: não enviar retroativamente fora da política; registrar supressão. |
| EC-FO-06-017 | Resposta sem vínculo confiável, token inválido ou tenant incorreto: negar sem exposição. |

Pré-condições de check-in e ausência: política publicada, identidade/autoridade verificada e reserva não cancelada. Prazo de tolerância, correção tardia e registro de conclusão ainda são questões abertas (B12).

## B06 — Arquitetura lógica
A extensão permanece no monólito modular. O disparo temporal usa worker e outbox existentes; não pressupõe um microserviço, engine de processo ou broker novo.

**Visão:** Booking → outbox/worker → Confirmation → FO-01 → resposta → Confirmation; Attendance consulta Booking.

| Responsável | Contrato / fronteira |
| --- | --- |
| Booking (MOD-03) | Publica bookingChanged; mantém identidade, revisão e estado da reserva. |
| Reminder (MOD-06) | Reutiliza planejamento temporal e dispatch; revalida elegibilidade e trata tentativas, sem interpretar intenção. |
| Confirmation (MOD-07) | Propriedade da confirmação, política e resposta; chama Booking por porta para alterações da reserva. |
| Attendance (MOD-08) | Registra chegada, ausência, correções e projeções de comparecimento. |
| FO-01 | Transporta mensagens/status; não é fonte de verdade da reserva nem da intenção. |
| FO-03 / FO-04 | Encaminham resposta vinculada. Botões e comandos conhecidos usam regra determinística; IA/humano para ambiguidade, sem bypass. |

### Modos de operação

Canal externo indisponível: reserva e check-in locais continuam; registrar pendência e falha, não fabricar confirmação. Worker indisponível: jobs persistidos recuperáveis; reavaliar elegibilidade após retomada. IA indisponível: botões determinísticos e operador continuam. Banco indisponível: não declarar novo estado sem commit comprovado.

A integração com FO-01 torna-se obrigatória apenas para confirmação automatizada habilitada. Nenhuma dependência externa passa a ser obrigatória para o agendamento básico.

## B07 — Informação e dados
As novas entidades pertencem ao FO-06. Referências a CRM, canal e atendimento não duplicam dados pessoais. Cada evidência vincula a identidade estável da reserva e sua revisão.

| Entidade candidata | Campos lógicos mínimos / relacionamento |
| --- | --- |
| ConfirmationPolicy | policyId, versão, escopo, zona, regras de envio, antecedência, janela de resposta, regra somente pendentes, canal habilitado. 1:N versões. |
| ConfirmationRequest | requestId, bookingId, bookingRevision, policyVersion, status, dueAt, expiresAt, responseAt, correlationId. 1:N por reserva/revisão, com uma situação efetiva derivada. |
| ConfirmationDispatch | dispatchId, requestId, ruleId, dueAt, logicalKey, state, providerMessageRef, attempts, lastError. 1:N tentativas por pedido; chave lógica única. |
| ConfirmationResponse | responseId, requestId, bookingRevision, externalEventId, actorRef, intent, receivedAt, outcome. Evidência append-only; duplicatas deduplicadas. |
| AttendanceRecord | bookingId, bookingRevision, status, arrivedAt, classifiedAt, actorRef, reason, revision; um estado efetivo por revisão. |
| AttendanceHistory | attendanceId, before/after, motivo, ator, instante, correlationId; correções sem apagar histórico. |

### Persistência por ação

| Ação | Leitura / gravação |
| --- | --- |
| Programar envio | Booking + política → request/dispatch; sem alteração de Booking. |
| Enviar | Ler revisão atual e dispatch → estado da tentativa e referência de provedor; efeito externo fora da transação. |
| Responder | Request, revisão e autoridade → response + estado efetivo + outbox quando necessário. |
| Check-in/ausência | Booking e Attendance → estado de presença + histórico em transação. |
| Reagendar/cancelar | Booking + revisão → invalidar pedidos/disparos futuros; preservar histórico. |

Guardar instantes UTC e zona de origem da política; regras locais versionadas. Retenção e anonimização de evidências seguem política a aprovar. Estado de entrega, intenção e comparecimento não compartilham um único campo.

## B08 — Contratos e integrações
Os contratos CTR-001–005 permanecem. Os seguintes nomes e payloads são candidatos de portas lógicas, não endpoints HTTP aprovados. FO-01 é dono do contrato de envio e callback de canal.

| ID / operação | Entrada mínima | Resultado / erros |
| --- | --- | --- |
| CTR-FO-06-006 / scheduling.publishConfirmationPolicy.v1 | scope, expectedVersion, policy, idempotencyKey | Versão publicada ou INVALID_INPUT / CONFLICT / FORBIDDEN |
| CTR-FO-06-007 / scheduling.recordConfirmationResponse.v1 | requestId, bookingRevision, intent, externalEventId, context | Estado de intenção / STALE_REVISION / FORBIDDEN / EXPIRED; replay seguro |
| CTR-FO-06-008 / scheduling.checkIn.v1 | bookingId, bookingRevision, idempotencyKey, context | AttendanceRecord / FORBIDDEN / INVALID_STATE / STALE_REVISION |
| CTR-FO-06-009 / scheduling.classifyAttendance.v1 | bookingId, bookingRevision, status, reason, idempotencyKey, context | Estado e revisão de presença / INVALID_STATE / CONFLICT / FORBIDDEN |
| CTR-FO-06-010 / scheduling.getAttendance.v1 | bookingId ou filtros, context | Projeção autorizada de intenção, entrega e presença; sem dados de outro tenant |
| CTR-FO-06-011 / scheduling.attendanceChanged.v1 | eventId, bookingId, bookingRevision, status, occurredAt, correlationId | Evento assíncrono, deduplicação por eventId |

### Integração de comunicação

FO-06 solicita envio a FO-01 por porta versionada (nome/ID canônico a reconciliar com FO-01). Envelope mínimo: tenant/contexto, destinationRef, requestId, bookingRevision, templateRef, correlationId, logicalKey. Callback: providerMessageRef, status, externalEventId, occurredAt; resposta: vínculo opaco à solicitação, intenção ou texto e identidade verificada.

Não confiar em tenant, ator ou revisão vindos apenas do payload do consumidor. Autenticar callback, resolver contexto no backend e validar relação. Evento de entrega atrasado não deve regredir estado terminal comprovado. Mudança incompatível exige versão nova e teste contratual; o provedor concreto e seus limites permanecem pendentes.

## B09 — Módulos, componentes e classes
O módulo Reminder (MOD-FO-06-06) é reutilizado. Dois módulos lógicos candidatos complementam Booking, Policy e Configuration; não correspondem obrigatoriamente a novos containers.

| ID | Módulo / responsabilidade |
| --- | --- |
| MOD-FO-06-06 (ext.) | Reminder: agendar e despachar pedidos, reconciliar status de envio; usa porta de FO-01. |
| MOD-FO-06-07 | Confirmation: política de pré-confirmação, solicitação, intenção, validade e revisão. |
| MOD-FO-06-08 | Attendance: check-in, classificação, correção e consultas/indicadores. |

### Classes candidatas adicionais

| ID | Símbolo / operações | Responsabilidade |
| --- | --- | --- |
| CLS-FO-06-013 | ConfirmationPolicy.evaluate() | Calcular janelas e elegibilidade; regra temporal. |
| CLS-FO-06-014 | ConfirmationPlanner.plan() | Criar/suprimir jobs idempotentes a partir de revisão. |
| CLS-FO-06-015 | DispatchConfirmationUseCase.execute() | Revalidar e solicitar envio por porta; reconciliar UNKNOWN. |
| CLS-FO-06-016 | RecordConfirmationResponseUseCase.execute() | Resolver revisão, autoridade, intenção e deduplicação. |
| CLS-FO-06-017 | AttendanceRecord.checkIn(), classify(), correct() | Invariantes de presença, ausência e correção. |
| CLS-FO-06-018 | RegisterCheckInUseCase.execute() | Operação transacional de chegada. |
| CLS-FO-06-019 | ClassifyAttendanceUseCase.execute() | Aplicar janela e política de classificação. |
| CLS-FO-06-020 | ConfirmationRepositoryPort / AttendanceRepositoryPort | Persistência abstrata, sem acesso direto por UI/IA. |
| CLS-FO-06-021 | ConfirmationChannelPort.send(), reconcile() | Abstração de comunicação; adaptador FO-01. |

Os símbolos são especificações candidatas. A composição liga portas existentes e unidades de trabalho; não se presume presença de classes no código. Booking mantém o controle das operações cancel/reschedule. Política de configuração estende MOD-05, sem duplicar Wizard.

## B10 — Aplicações e configuração
O Wizard WIZ-FO-06-001 é ampliado na etapa Políticas, sem novo método de elicitação nem novo portal público. A Agenda e o Detalhe da reserva passam a apresentar estados independentes.

**Visão:** Agenda com intenção, entrega e presença separadas; Wizard configura política de confirmação.

| Campo / interação | Regra de interface e validação |
| --- | --- |
| Ativar pré-confirmação | Exigir canal disponível e autorizado antes de publicar; preview em draft não envia. |
| Dia anterior / mesmo dia / antecedência | Permitir regras locais e relativas; validar zona, janelas e horários proibidos. |
| Somente pendentes | Padrão proposto para reforço no mesmo dia; não enviar nova solicitação a quem confirmou. |
| Janela de resposta / tolerância | Configuração separada; não usar ausência de resposta como ausência física. |
| BTN-FO-06-005 · Registrar chegada | Exibir se autoridade e estado permitem; loading; confirmação ou erro; backend revalida. |
| Correção de presença | Ação explícita, motivo obrigatório e histórico; não apagar evidência original. |

Mensagem ilustrativa: “Olá, bom dia! Seu agendamento está marcado para hoje, às 15h. Você poderá comparecer?” Opções: Confirmar presença · Reagendar · Cancelar. A UI deve indicar que se trata de intenção, não de chegada; evitar detalhes sensíveis. O canal e formato de botões dependem do contrato FO-01.

## B11 — Implementação física e implantação
Mantém NestJS modular, PostgreSQL por tenant, worker, outbox e ambientes já propostos. Esta extensão não altera topologia nem provedor de hospedagem. Tabelas e constraints abaixo são candidatas.

| Objeto físico candidato | Integridade / controle |
| --- | --- |
| confirmation_policies | Chave escopo + versão; vigência explícita e uma publicação ativa por escopo aplicável. |
| confirmation_requests | FK booking e revisão de referência; status efetivo consistente; índice de expiração. |
| confirmation_dispatches | Unique lógico (bookingId, bookingRevision, policyVersion, ruleId, dueAt); índice de dueAt/state; claim/lease e fencing. |
| confirmation_responses | Unique por origem/evento externo no tenant; vínculo com request e revisão; histórico auditável. |
| attendance_records / history | Unique bookingId + bookingRevision para estado efetivo; revisão otimista/lock, histórico no mesmo commit. |

### Fronteiras transacionais e recuperação

T1: criar reserva ou nova revisão e outbox bookingChanged na mesma transação. T2: consumidor idempotente cria/invalida planejamento após evento; revalida revisão atual. T3: claim/lease transacional e revalidação imediatamente antes da tentativa externa; envio fora do commit. T4: persistir retorno/status, reconciliar UNKNOWN quando provedor suporta; sem suporte, sinalizar resultado incerto para política/operador, evitando reenvio cego. T5: resposta/check-in/classificação persistem estado e histórico atomicamente, com autorização atual e revisão esperada.

Cancelamento/reagendamento pode competir com envio já em trânsito. Não prometer entrega exatamente uma vez nem recolhimento de mensagem; token de revisão evita efeitos obsoletos. Na retomada, reprocessar jobs elegíveis, suprimir vencidos e reconciliar claims expirados.

### Observabilidade e implantação

Métricas: pedidos planejados/enviados/suprimidos, atraso, falhas, UNKNOWN, respostas obsoletas, deduplicações e divergência de classificação. CorrelationId conecta outbox, dispatch e callback. Migrações aditivas versionadas, staging com dados sintéticos e provedor mock/sandbox identificado; produção só após homologação. Sem segredos, números reais ou dados sensíveis no GitHub.

## B12 — Composição, aceite e rastreabilidade
Testes abaixo são especificados, não executados. Mantêm a estrutura do padrão mestre e o confronto por commit/iteração, sem criar planejamento ou cronograma.

| ID | Rastreabilidade | Cenário / oráculo |
| --- | --- | --- |
| TST-FO-06-013 | RF-010/011 · RN-008 · AC-002 | Reserva 15h; regra 10h local → um disparo elegível às 10h, nunca após início; testar dia anterior e antecedência. |
| TST-FO-06-014 | RF-011/015 · EC-010/013 · AC-004 | Falha/timeout de envio → reserva preservada, status recuperável; reconciliar antes de repetir. |
| TST-FO-06-015 | RF-012 · INV-006/009 · EC-011/012 · AC-003/006 | Resposta duplicada e resposta de revisão antiga → um efeito válido, nenhum efeito obsoleto. |
| TST-FO-06-016 | RF-012/015 · RN-010/012 · EC-015 | Sem resposta/recusa → reserva mantida até comando autorizado; estado explícito. |
| TST-FO-06-017 | RF-013/014 · INV-008/010 · EC-014 · AC-005/006 | Confirmou sem chegar → não PRESENTE; check-in concorrente/duplicado e classificação respeitam estado único. |
| TST-FO-06-018 | RF-011/012 · RN-011 · EC-012/016 | Reagendar/cancelar concorrente com job → suprimir futuro; resposta antiga não altera reserva. |
| TST-FO-06-019 | RF-012/013/016 · EC-017 · RNF-SEC-001 | Tenant, identidade e vínculo incorretos → negar sem vazamento ou alteração. |
| TST-FO-06-020 | RF-014/016 · RN-013/014 | Correção com motivo e autoridade; indicadores excluem cancelados, mantêm não classificados separados. |
| TST-FO-06-021 | RF-010/011 · RNF-TIM-001 | Zona ambígua/inválida, job atrasado, reserva próxima → regra publicada ou supressão explícita. |
| TST-FO-06-022 | RF-010/015 · RNF-USA-001/PRV-001 | Wizard e interface por teclado, estados com texto, mensagem minimizada; publicação válida. |

### Composição e aceite

RF-010/011 → MOD-05/06/07 → CTR-006 + porta FO-01; RF-012/015 → MOD-07 → CTR-007/010; RF-013/014/016 → MOD-08 → CTR-008/009/010/011. Cada teste é ligado à revisão da especificação e ao SHA quando executado. O confronto permanece não avaliado.

## B12 — Questões abertas e revisão documental
A inclusão funcional foi autorizada pelo proprietário nesta conversa. Os valores exatos, contratos de provedor e políticas de operação ainda exigem aprovação. Nenhum teste de runtime foi realizado.

| ID | Questão em aberto / efeito |
| --- | --- |
| QST-FO-06-009 | Horários padrão, zona, janelas locais permitidas, antecedência mínima/máxima, regra para agendamentos muito próximos e mudança de horário de verão. |
| QST-FO-06-010 | Prazo de confirmação, tolerância de atraso, check-in antecipado, critérios de ausência, classificação manual ou automática, correções e conclusão do serviço. |
| QST-FO-06-011 | Canal e template, opt-in/autorização de envio, identificação do destinatário, semântica de botões, callbacks e reconciliação conforme provedor FO-01. |
| QST-FO-06-012 | Retenção de solicitação/evento/chave, limites de retry e atraso, política de resultado incerto e restore de jobs. |
| QST-FO-06-013 | Precedência de políticas por organização/workspace/recurso, revisão de reservas existentes e autoridade de operador, consumidor e gestor. |

### Indicadores de comparecimento

Proposta: taxa de confirmação = reservas elegíveis com intenção CONFIRMADA / reservas elegíveis solicitadas. Taxa de no-show = AUSENTE / (PRESENTE + AUSENTE), considerando apenas revisões válidas, janela encerrada e escopo/período definido. Cancelados, reagendados superados e não classificados devem aparecer separadamente. Denominador zero: não aplicável, não 0%. Política final a validar em QST-010.

### Revisão dos 72 critérios

Os critérios do Anexo A continuam idênticos. A revisão anterior não foi homologada. Reavaliar especialmente B01 (escopo/capacidades), B02 (estados/regras/autoridade), B03–B05 (RF/RNF/jornadas), B06–B09 (contratos, dados, componentes), B10 (Wizard), B11 (transação, falhas, operação) e B12 (aceite/rastreabilidade). Não alterar o status para aprovado sem evidência documental suficiente.

### Glossário adicional

Pré-confirmação: intenção futura. Check-in: registro de chegada efetiva. No-show: ausência classificada conforme política. Dispatch: tentativa de envio planejada. Fence: verificação de revisão/claim para impedir processamento obsoleto. Lease: concessão temporária de processamento. UNKNOWN: resultado não conclusivo para o observador.
