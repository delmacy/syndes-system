# FO-06 — Revisão de engenharia v0.4.0
Data: 30/11/2026 (America/Sao_Paulo). Escopo autorizado: encaixe condicional, fila de interessados e teste isolado do bloco. Detalhamento em revisão. V00-STD-001, V00-STD-002, 12 volumes e Stage Assembly v0.6 permanecem inalterados. Este caderno prevalece sobre pontos expressamente alterados da v0.3 e do texto-base. Não comprova implementação. Todos os IDs abreviados neste caderno pertencem ao FO-06, salvo indicação contrária.

## B01 — Negócio, escopo e capacidades
A lista de espera deixa de ser uma exclusão do recorte. Pagamentos, recorrência, capacidade coletiva, múltiplos recursos por reserva, portal público e agenda externa como autoridade continuam fora. A otimização é opcional por empresa/escopo. Não cria overbooking nem um estado de pré-reserva.

| ID | Capacidade | Resultado |
|---|---|---|
| CAP-FO-06-009 | Encaixe condicional | Liberar horário não confirmado e sem chegada após tolerância, somente segundo política publicada. |
| CAP-FO-06-010 | Fila e oferta de encaixe | Selecionar interessados compatíveis com tempo restante, oferecer e reservar atomicamente quando houver aceite válido. |
| CAP-FO-06-011 | Medir ocupação recuperada | Exibir encaixes efetivos, tempo recuperado e motivos de não aproveitamento. Receita depende de FI, fora do recorte. |

Atores: gestor publica regras; atendente gerencia fila, protege/libera horário e resolve conflitos; consumidor recebe aviso, confirma intenção, manifesta interesse e aceita oferta; worker executa disparos elegíveis. FO-06 é autoridade da agenda, ofertas e fila; FO-01 transporta mensagens, FO-02 identifica consumidor, FO-05 fornece serviço/duração, FO-03/04 encaminham respostas autorizadas; FO-10 consome indicadores quando integrado.

## B02 — Processos, regras e estados
A regra RN-010 continua válida por padrão: silêncio ou falha de entrega não cancela nem registra ausência. RN-013 estende-se ao encaixe. Exclusão da fila em B01 v0.3 é substituída. Dez minutos são um exemplo configurável, não um valor fixo universal.

| ID | Regra |
|---|---|
| RN-FO-06-015 | Política de encaixe desativada por padrão; habilitação por gestor, versão e comunicação prévia verificável. Sem comunicação confiável, não liberar automaticamente; encaminhar ao operador. |
| RN-FO-06-016 | A reserva sem confirmação pode ficar SUJEITA_A_ENCAIXE; continua ocupando recurso até liberação efetiva. Confirmação válida enquanto ativa remove a condição, sem modificar o horário. |
| RN-FO-06-017 | Liberação apenas se instante >= início + tolerância, política vigente da reserva permite, revisão atual, sem check-in e sem proteção manual. Modo manual requer operador autorizado; modo automático requer identidade de serviço e revalidação. |
| RN-FO-06-018 | Liberação registra motivo, ausência conforme política, histórico e evento atomicamente. Chegada/confirmacão concorrente e liberação serializam pelo mesmo registro/revisão; após liberação não restaurar ocupação por resposta tardia. |
| RN-FO-06-019 | Calcular janela residual a partir de agora e do próximo compromisso/bloqueio/fim da disponibilidade; duração + preparação + intervalos deve caber no recurso elegível. Não atrasar a agenda seguinte. |
| RN-FO-06-020 | Fila depende de manifestação de interesse válida, identidade, escopo, serviço, recursos e disponibilidade; seleção por ordem, compatibilidade ou intervenção autorizada, com desempate determinístico. |
| RN-FO-06-021 | Oferta expira e não reserva recurso. Aceite revalida prazo, elegibilidade, disponibilidade e autoridade; apenas uma reserva concorrente pode ocupar recurso exclusivo. Sem aceite, continuar conforme política, sem cobrança. |
| RN-FO-06-022 | Reagendamento/cancelamento/invalidação da janela suprime ofertas/jobs obsoletos. Chegada tardia após liberação: oferecer novo horário; correção auditada não restabelece automaticamente reserva. |

Dimensões independentes: Booking mantém CONFIRMADA/CANCELADA/REALIZADA e ganha LIBERADA_POR_AUSENCIA (terminal para ocupação); confirmação permanece NAO_SOLICITADA/PENDENTE/CONFIRMADA/RECUSADA/EXPIRADA; comparecimento AGUARDANDO/PRESENTE/AUSENTE; elegibilidade de encaixe PROTEGIDA/SUJEITA_A_ENCAIXE; fila ATIVA/ATENDIDA/RETIRADA/EXPIRADA; oferta PENDENTE/ACEITA/RECUSADA/EXPIRADA/INVALIDADA. Aceite só é ACEITA após commit de nova reserva; se falhar, não marcar como aceita. Estado de entrega e UNKNOWN do cliente não equivalem a estado de domínio.

| ID | Invariante |
|---|---|
| INV-FO-06-011 | Reserva original ativa e encaixe confirmado nunca se sobrepõem para o mesmo recurso exclusivo. Elegibilidade não libera ocupação. |
| INV-FO-06-012 | Liberação por ausência não precede o limite temporal nem suplanta check-in vigente ou proteção manual. |
| INV-FO-06-013 | Cada oferta aceita referencia uma única nova reserva válida; revisão obsoleta, duplicação e atraso não produzem novo efeito. |
| INV-FO-06-014 | Histórico da reserva original e do encaixe é independente; não reusar ID ou sobrescrever consumidor. |

## B03 — Requisitos funcionais
| ID | Obrigação | Aceite observável |
|---|---|---|
| RF-FO-06-017 | Configurar política de encaixe e tolerância. | Publicação autorizada, versionada; opção manter reserva continua padrão. |
| RF-FO-06-018 | Marcar/retirar condição de encaixe conforme confirmação e política. | Sem resposta não libera; confirmação antes de liberação retira condição; resposta antiga não modifica revisão. |
| RF-FO-06-019 | Liberar reserva elegível, manual ou automaticamente. | Somente no limite ou após, sem check-in, proteção ou revisão conflitante; histórico e evento. |
| RF-FO-06-020 | Gerenciar fila de interessados. | Entrada/retirada/expiração autorizadas; só interessados válidos no escopo são candidatos. |
| RF-FO-06-021 | Calcular janela residual e priorizar candidatos. | Duração total cabe no intervalo disponível; critérios e motivo de exclusão rastreáveis. |
| RF-FO-06-022 | Emitir oferta e registrar aceite, recusa ou expiração. | Aceite válido cria nova reserva por CTR-002; oferta não ocupa intervalo; duplicação recupera resultado. |
| RF-FO-06-023 | Consultar agenda, encaixes e indicadores. | Reserva original preservada no histórico; distinguir ausência, liberação, oferta e encaixe efetivo. |

AC-FO-06-007: reserva às 15h, tolerância 10 min; check-in às 15h09 preserva; às 15h10, sem chegada e condições satisfeitas, pode liberar. AC-008: próxima reserva 15h30; às 15h10 só serviços cuja ocupação total <=20 min são elegíveis. AC-009: dois aceites concorrentes resultam em no máximo uma nova reserva. AC-010: política desativada, aviso não comprovado, revisão antiga ou proteção manual impedem liberação automática. AC-011: timeout pós-commit recupera resultado pela chave original.

## B04 — Requisitos não funcionais
Estender SEC-001, CON-001, REL-001, OBS-001, USA-001, TIM-001 e PRV-001. Autorização real no backend; negar por padrão. Check-in, liberação, proteção e aceite não competem fora do controle de concorrência. A janela considera instantes e zona do estabelecimento, sem confiar em relógio do cliente; registrar atraso do worker. Ofertas e avisos minimizam dados pessoais, respeitam autorização de contato e não expõem fila a outros consumidores. Estado e erro devem ter rótulo textual, foco acessível e feedback. Não assumir SLA ou desempenho a partir de memória; métricas candidatas anteriores permanecem pendentes de homologação real.

## B05 — Jornadas, decisões e exceções
Novos UC-FO-06-009 (avaliar/liberar horário condicional), UC-010 (gerir fila de interessados), UC-011 (ofertar e aceitar encaixe). UC-001/002/003/004/005/006/007/008 são estendidos quando afetados. SG abaixo são chaves locais candidatas; o Stage Assembly preserva Montagem, Script da etapa e Eventos técnicos. Draft/hover não grava reserva.

| Jornada | Etapas confirmadas / alternativas |
|---|---|
| UC-009 | SG-091 job ou operador avalia revisão/política; SG-092 decisão de elegibilidade; SG-093 comando de liberação, autorização atual e commit; SG-094 horário liberado ou protegido/conflito/UNKNOWN. |
| UC-010 | SG-101 solicitar entrada com preferências; SG-102 validar interesse, serviço e autoridade; SG-103 persistir entrada; SG-104 consultar, retirar ou expirar. |
| UC-011 | SG-111 consultar janela/candidatos; SG-112 selecionar e emitir oferta; SG-113 aguardar resposta; SG-114 revalidar e reservar; SG-115 apresentar reserva, conflito, recusa, expiração ou UNKNOWN. |

DEC-FO-06-003: liberação — regras em ordem, primeira correspondência; negar por ausência de dado ou revisão inválida. A condição temporal usa o instante de decisão no servidor, não o relógio do navegador.
| Condição | Resultado |
|---|---|
| Reserva inativa, revisão divergente ou autoridade ausente | Rejeitar/suprimir |
| Política desabilitada, aviso não comprovado ou proteção vigente | Manter; operador avalia se cabível |
| Check-in vigente ou confirmação válida anterior à liberação | Preservar reserva |
| Antes do limite | Aguardar |
| Limite atingido; modo manual sem aprovação | Solicitar intervenção |
| Demais condições satisfeitas | Tentar liberação transacional, não prometer sucesso antes do commit |

DEC-FO-06-004: oferta/aceite — interesse ativo, prazo válido, recurso/serviço compatíveis, janela residual suficiente e autorização válida são necessários. Falha de qualquer condição rejeita ou invalida oferta; sucesso tenta CTR-002 sob proteção concorrente. Sem disponibilidade, nenhuma reserva é criada.

| ID | Exceção | Recuperação |
|---|---|---|
| EC-FO-06-018 | Confirmação/check-in disputa com liberação | Serializar revisão; operação vencedora define estado; perdedora relê e retorna resultado explícito. |
| EC-FO-06-019 | Aviso ausente, política revogada ou proteção | Manter reserva; intervenção autorizada, sem bypass. |
| EC-FO-06-020 | Janela residual curta ou bloqueio novo | Excluir candidato, reconsultar; não invadir horário seguinte. |
| EC-FO-06-021 | Dois aceites ou disputa com reserva normal | Única nova reserva válida; demais conflito. |
| EC-FO-06-022 | Oferta expirada, antiga ou duplicada | Rejeitar obsoleta; mesma chave/conteúdo recupera resultado existente. |
| EC-FO-06-023 | Timeout após liberar/aceitar | UNKNOWN observado; consultar/repetir operação original; nunca liberar ou reservar novamente às cegas. |
| EC-FO-06-024 | Chegada após liberação | Informar e propor alternativa; correção de presença não reocupa recurso. |
| EC-FO-06-025 | Canal/worker indisponível | Manter situação segura, registrar pendência; reconciliar e suprimir vencidos ao retomar. |
| EC-FO-06-026 | Interesse, tenant ou identidade inválidos | Negar sem revelar fila/reserva; registrar evidência mínima. |

## B06 — Arquitetura lógica e posicionamento
Três vistas complementares: (1) mapa geral dos 9 setores e destaque FO-06; (2) contexto com provedores/consumidores; (3) composição interna dos nove módulos. CORE transversal não é décimo setor. FO-06 vive no Front Office, mas usa capacidades transversais. Os 12 stacks lógicos e sete grupos de implantação permanecem. Nenhuma seta implica um microserviço, acesso direto a tabelas ou integração já implementada.

| Relação | Contrato/responsabilidade |
|---|---|
| Shell / aplicações → FO-06 | UI e comandos; domínio valida, sem gravação direta. |
| FO-03 / FO-04 → FO-06 | Atendimento/IA solicitam consulta e operações via portas; FO-06 decide regras. |
| FO-06 → FO-02 / FO-05 | Consultar consumidor, serviço e duração; não duplicar cadastro. Obrigatórios para reserva real. |
| FO-06 ↔ FO-01 | Envio, callback e reconciliação; condicional para comunicação automatizada. |
| FO-06 → FO-10 | Eventos/projeções de indicadores; integração consumidora opcional. |
| FO-06 → CORE / IAM / execução / dados | Contexto, autoridade, relógio, UoW, outbox, evidência; mínimo por portas, sem motor completo. |

Composição: Resource (01) e Policy (04) alimentam Availability (02); Booking (03) é autoridade da ocupação e usa 02/04; Configuration (05) publica configuração validada; Reminder (06) agenda disparos; Confirmation (07) controla intenção e consulta 03; Attendance (08) registra chegada e ausência; Waitlist & Slot Optimization (09) seleciona candidatos, oferta e solicita liberação/booking pela operação autorizada de 03/08. Outbox e jobs desacoplam notificação; 09 não grava Booking diretamente. A liberação sincroniza 03 e 08 na mesma UoW; não adotar saga desnecessária para transação local. Canal ausente não interrompe reserva/check-in; oferta manual se autorizada. Dependência obrigatória ausente impede ação afetada, não autoriza resposta inventada.

## B07 — Informação e dados
| Entidade candidata | Campos / integridade |
|---|---|
| SlotOptimizationPolicy | scope, version, enabled, toleranceMinutes, confirmationCutoff, releaseMode, priorityRule, noticeRequired, protectionRule; versão associada à reserva. |
| BookingEligibility | bookingId, bookingRevision, state, policyVersion, evaluatedAt, noticeEvidenceRef, protectedBy/reason; derivação ou registro versionado a decidir. |
| WaitlistEntry | entryId, tenant/escopo, customerRef, serviceRef, preferredWindow, resourcePreference, state, joinedAt, expiresAt, revision. |
| SlotOffer | offerId, entryId, releasedBookingRef (opcional), resourceId, interval, expiresAt, revision, state, responseRef, acceptedBookingId; uma aceitação efetiva. |
| SlotReleaseHistory | bookingId, revision, limitAt, releasedAt, actorRef, policyVersion, reason, attendanceRef, correlationId; evidência imutável conforme retenção. |

FO-06 mantém entidades próprias; somente referências a CRM e catálogo. Projeção da agenda e indicadores é derivada de estado efetivo e histórico; não fonte de autoridade. Rascunho de oferta não reserva. Retenção, anonimização e política de exclusão seguem aprovação global e QST-012. No harness os mesmos tipos lógicos são persistidos em memória, sem afirmar durabilidade.

## B08 — Contratos e integrações
IDs novos são candidatos, preservando CTR-001 a 011; prefixo scheduling. e sufixo .v1 em todos. Contexto inclui tenant, ator, escopo e correlação fornecidos por adapter confiável; chave de idempotência, revisão esperada e resultado lógico nos comandos mutáveis.
| ID / operação | Entrada principal | Resultado / erros |
|---|---|---|
| CTR-FO-06-012 publishOptimizationPolicy | scope, expectedVersion, policy, key | version / INVALID_INPUT, FORBIDDEN, CONFLICT |
| CTR-FO-06-013 releaseEligibleSlot | bookingId, revision, key, reason | releaseId / NOT_ELIGIBLE, STALE_REVISION, FORBIDDEN, CONFLICT |
| CTR-FO-06-014 manageWaitlist | action, entryId?, preference, revision?, key | entry / INVALID_INPUT, FORBIDDEN, CONFLICT |
| CTR-FO-06-015 listEligibleCandidates | resourceId, window, scope | candidates + reasons / FORBIDDEN, DEPENDENCY_UNAVAILABLE |
| CTR-FO-06-016 issueSlotOffer | entryId, resourceId, interval, expiresAt, key | offer / NOT_ELIGIBLE, CONFLICT, FORBIDDEN |
| CTR-FO-06-017 respondSlotOffer | offerId, revision, intent, responseRef, key | result + bookingId se aceito / EXPIRED, STALE_REVISION, CONFLICT, FORBIDDEN |
| CTR-FO-06-018 slotOptimizationChanged | eventId, booking/offer refs, state, occurredAt, correlationId | evento assíncrono; deduplicar por eventId |

CTR-002 permanece proprietário de criar reserva; 017 orquestra o mesmo caso de uso em UoW compatível, sem duplicar lógica. Em timeout, consultar registro de operação sob autoridade atual ou repetir mesma chave e fingerprint; resultado de negócio separado de erro de transporte. Não inventar autenticação de provedor; contratos FO-01, IAM e Core serão homologados posteriormente.

## B09 — Módulos, componentes e classes
MOD-FO-06-09 Waitlist & Slot Optimization (novo, lógico); 01–08 preservados. Booking e Attendance evoluem para liberação atômica; Policy/Configuration recebem regra; Reminder agenda avaliação/oferta; Confirmation retira elegibilidade quando confirmação válida chega. Portas não equivalem a novos containers.
| ID candidato | Símbolo / responsabilidade |
|---|---|
| CLS-FO-06-022 | SlotOptimizationPolicy.evaluate() — condição, prazo, proteção e elegibilidade. |
| CLS-FO-06-023 | ReleaseEligibleSlotUseCase.execute() — autorizar, revalidar, coordenar Booking e Attendance na UoW. |
| CLS-FO-06-024 | WaitlistEntry / ManageWaitlistUseCase — interesse, retirada, expiração. |
| CLS-FO-06-025 | CandidateMatcher.rank() — janela, compatibilidade, prioridade e desempate. |
| CLS-FO-06-026 | IssueSlotOfferUseCase.execute() — criar oferta não bloqueante, evento e prazo. |
| CLS-FO-06-027 | RespondSlotOfferUseCase.execute() — aceitar/recusar; chamar Booking, persistir efeito e resultado atomicamente. |
| CLS-FO-06-028 | WaitlistRepositoryPort / SlotOfferRepositoryPort — abstrações de persistência. |

## B10 — Aplicações e configuração
WIZ-FO-06-001 recebe política opcional: habilitar encaixe; tolerância; prazo de pré-confirmação; modo manual/automático; comunicação prévia; proteção manual; fila; prioridade; validade da oferta. Publicação valida coerência de horários, versão, autorização e aviso. Sem configuração válida, manter reserva. Defaults de tolerância e prazo não estão aprovados.
| Interface / ação | Comportamento |
|---|---|
| Agenda / detalhe | Rótulos separados: reserva, confirmação, comparecimento, elegibilidade. Exibir limite, política e motivo. |
| Proteger/liberar horário | Botão condicionado por autorização, instante e estado; confirmação explícita, loading, sucesso, conflito ou UNKNOWN; backend revalida. |
| Fila de espera | Ordenação e filtros, duração total, motivo de exclusão, retirada autorizada. |
| Oferta de encaixe | Mostrar prazo, intervalo e condição de disponibilidade; aceitar/recusar; não prometer reserva até commit. |
| Resposta tardia | Mensagem clara e alternativa; nenhuma troca implícita de cliente. |

Mensagem ilustrativa: “Seu horário está reservado até o limite de tolerância informado. Sem confirmação e sem chegada até esse limite, o horário poderá ser liberado conforme a política do estabelecimento.” A comunicação deve ocorrer antes da aplicação da condição, não apenas após a perda do horário.

## B11 — Persistência, implantação e laboratório isolado
Arquitetura hexagonal: domínio e casos de uso reais, adaptadores substituíveis. No laboratório FO-06, usar NestJS (contexto mínimo) e UI real do recorte, portas para dependências; não construir IAM/CRM/Core completos. Em produção a mesma lógica de domínio usa adaptadores definitivos. Ambiente DEV isolado, fixtures sintéticas; nenhuma mensagem real, segredo, login de produção ou dados reais. Adapter de identidade de teste não pode ser registrado no perfil de produção; inicialização deve falhar se configuração proibida. Não aceitar identidade/tenant arbitrário enviado pelo cliente como autorização real.

| Dependência | Substituto de teste | Limite |
|---|---|---|
| IAM / contexto Core | Fake de identidade e política; tenants A/B, gestor, operador, consumidor, worker, deny/revogação; fixtures de claims | Não testa assinatura JWT, sessão, revogação distribuída ou OpenFGA/Keycloak. |
| Repositórios / UoW | Fake in-memory com isolamento por tenant, snapshots/rollback, revisão e mutex por recurso ou serialização global controlada | Não prova SQL, locks reais, transação, durabilidade ou restart de processo. |
| FO-02 / FO-05 | Fixtures e stubs de consumidores, serviços, duração e indisponibilidade | Não prova contratos/ACL reais dos provedores. |
| FO-01 | Spy/fake de envio, callbacks, falhas, timeout antes/depois de efeito, deduplicação | Não envia WhatsApp/e-mail real; não comprova entrega física. |
| Clock / scheduler / outbox | Relógio controlável, avanço explícito, worker tick, fila/outbox em memória e falhas injetadas | Não prova execução durável, perda de nó, timezone de infra ou recuperação real. |
| IDs / observabilidade | Geradores determinísticos e coletor de eventos em memória | Não comprova pipeline de logs/telemetria real. |
| Shell / outros blocos | Host de teste com seletor de persona, tenant e cenário, sem login real | Rotas e componentes FO-06 reais; seletor exclusivo de DEV/test. |

O fake deve representar a semântica do contrato, não devolver sucesso incondicional. Usar stubs para respostas programadas, spies para observar chamadas, mocks para expectativas de interação, fakes para comportamento com estado. Injetar adapters no composition root por perfis test/lab/real. Mesmos DTOs, portas, guards de domínio e testes de contrato; evitar if(mock) na lógica empresarial. Uma barreira de concorrência em memória permite teste determinístico de regras, não homologação PostgreSQL.

Persistência candidata: optimization_policies, waitlist_entries, slot_offers, slot_release_history; unique por versão e identidade/escopo; índices de expiração; controle de revisão, FK e constraint de ocupação quando aplicável. T6: lock/fence da reserva/revisão, revalidar autoridade, instante, confirmação, presença e proteção; liberar + classificar ausência + histórico + outbox + operação na mesma transação. T7: validar oferta/prazo e janela, criar Booking via mesma UoW e marcar oferta aceita/entrada atendida + histórico + outbox + operação. Nenhuma chamada de canal no commit; publicar após. Se não for possível compartilhar transação com adapter futuro, reavaliar contrato e mecanismo de compensação, não presumir atomicidade. Replay após timeout usa registro de operação, fingerprint e autoridade atual.

## B12 — Estratégia de testes, composição e aceite
Teste o bloco real contra dependências controladas. O Stage Assembly é especificação/simulação de comportamento, não prova de código executado. Matriz de níveis: L0 validação de documentos/schemas; L1 unitário (domínio puro e relógio); L2 componente (casos de uso reais + fake repositories/UoW/ports); L3 API e E2E isolados (HTTP e UI reais do FO-06 + adapters simulados); L4 integração real (PostgreSQL, IAM/Core, provedores sandbox e contratos reais); L5 homologação staging (sistema integrado, dados sintéticos, desempenho, restauração e segurança). L4/L5 não são exigidos para provar lógica isolada, mas são obrigatórios antes de declarar integração/produção nos requisitos aplicáveis.

| Evidência | Níveis isolados | Homologação exigida |
|---|---|---|
| Regras, decisões, estados, autorização da aplicação | L1/L2/L3, positivos/negativos | L4 para identidade e contexto reais |
| Transações, concorrência e idempotência | L2/L3 simulam interleaving, rollback e perda de resposta | L4 PostgreSQL real, paralelismo independente e restart |
| Disparos, atraso, falhas e replay | L1/L2 com relógio e fault injection, L3 UX | L4 worker/outbox e provedor sandbox; L5 restore |
| UI, jornada, acessibilidade | L3 browser real; Playwright candidato | L5 Smoke integrado; auditoria contextual |
| Desempenho e isolamento | L2/L3 sem alegar p95 ou segurança de infraestrutura | L4/L5 com volumes, ambiente e identidades reais de teste |

Ferramentas candidatas: Jest ou Vitest conforme repo; Supertest para HTTP Nest; Playwright para browser; JSON Schema e validador existente para docs. Contratos comuns com suíte reutilizável para fake e adapter real; resultados de cada perfil registrados separadamente. Fixtures reiniciadas a cada teste, clock congelado e seed conhecida; não dormir minutos nem depender da rede. Casos concorrentes com barreiras controladas. CI por commit/PR executa níveis disponíveis, publica relatórios por SHA, baseline, perfil de adapter e ambiente; falha bloqueia escopo afetado; teste não executado é PENDENTE/SKIP justificado, nunca PASS. O mesmo teste roda com adapter real quando disponível; divergência corrige adapter ou revisão explicitamente aprovada, não relaxar oráculo para passar. Nenhum workflow criado nesta revisão.

## B12 — Matriz de testes de referência
TST-001–012 (base) e TST-013–022 (v0.3) preservados. Níveis iniciais: 001–007, 009–011, 013–021 em L1/L2 e cenários selecionados L3; 012/022 em L3. TST-008 desempenho fica pendente de L5 (p95 candidato); 002/003/005/006/014/015/017/018/019 exigem repetição L4 para garantias de banco, IAM, outbox e provedor aplicáveis. Demais contratos/UX repetidos na integração conforme dependência.

| ID | RF / EC | Cenário e oráculo | Nível inicial / definitivo |
|---|---|---|---|
| TST-FO-06-023 | RF-017/018; EC-019 | Política off/aviso ausente/proteção → não liberar; confirmação anterior remove condição. | L1/L2 → L4 |
| TST-FO-06-024 | RF-019; AC-007 | 14:59, 15:09:59, 15:10:00; liberar somente a partir do limite com condições satisfeitas. | L1/L2 → L4 |
| TST-FO-06-025 | RF-019; EC-018 | Check-in antes da disputa preserva; se liberação primeiro, chegada posterior não reocupa; nenhum estado incompatível. | L2 → L4 |
| TST-FO-06-026 | RF-020; EC-026 | Interesse ativo, retirada, expiração; tenant errado não lê/escreve. | L2/L3 → L4 |
| TST-FO-06-027 | RF-021; AC-008 | 15:10–15:30: 15/20 min elegíveis se total cabe; 30 min excluído; bloqueio novo invalida. | L1/L2 → L4 |
| TST-FO-06-028 | RF-021; RN-020 | Prioridade e empate determinísticos; candidato incompatível excluído. | L1/L2 |
| TST-FO-06-029 | RF-022; EC-021 | Dois aceites concorrentes e reserva comum competindo → no máximo uma reserva nova no intervalo. | L2 → L4 |
| TST-FO-06-030 | RF-022; EC-022 | Oferta não bloqueia; prazo expirado/revisão obsoleta rejeitados; duplicata recupera resultado. | L2/L3 → L4 |
| TST-FO-06-031 | RF-019/022; EC-023 | Timeout após commit, antes de commit, em progresso e não recebido; mesma chave e fingerprint; sem duplicação. | L2/L3 → L4 |
| TST-FO-06-032 | RF-019/023; EC-024 | Original chega após liberação/encaixe; novo horário sem sobreposição; histórico preservado. | L2/L3 → L4 |
| TST-FO-06-033 | RF-018/022; EC-025 | Job/FO-01 falha, replay de callback, reagendamento/cancelamento concorrente; suprimir obsoletos, não fabricar resposta. | L2 → L4/L5 |
| TST-FO-06-034 | RF-017/019/022; EC-026 | Revogação de autorização após seleção; negar na ação; seletor fake indisponível em produção. | L2/L3 → L4 |
| TST-FO-06-035 | RF-023 | Contar encaixes somente após commit; duração recuperada não excede janela; excluir cancelados e separar não classificados. | L1/L2 → L4 |
| TST-FO-06-036 | RF-017/018/020/022; USA-001 | Wizard, agenda, fila e aceite por teclado, estados textuais, conflitos e UNKNOWN legíveis. | L3 → L5 |

Rastreabilidade: CAP-009 → RF-017–019 → UC-009 → DEC-003/INV-011–012 → CTR-012/013 → MOD-03/04/08/09 → CLS-022/023 → TST-023–025/031/034. CAP-010 → RF-020–022 → UC-010/011 → DEC-004 → CTR-014–017 → MOD-09/03 → CLS-024–028 → TST-026–034. CAP-011 → RF-023 → CTR-018 + consultas → TST-035/036. Cobertura inicial não é conclusão: distinguir completude documental, implementação, conformidade isolada e integração real.

## B12 — Pendências, indicadores e decisão de aceite
QST-FO-06-014: tolerância, prazo da condição, precedência por escopo, aceitação/comunicação verificável e modo padrão (manual/automático); dez minutos ilustrativos. QST-015: política de prioridade, desempate, oferta simultânea ou sequencial, validade e retirada; não oferecer como reserva garantida. QST-016: definição exata da janela residual e buffers por recurso/serviço, escolha de constraint física e correção tardia. QST-017: contratos do Core mínimo, IAM, CRM, catálogo, comunicação e framework de teste reais; homologar substituição dos adapters e impedir perfil fake fora do laboratório. QST-018: retenção das evidências, recuperação de jobs, métricas de ocupação e metas. Todas mantêm estado aberto; decisões de escopo autorizadas não equivalem a aprovação de detalhes.

Indicadores propostos: reservas elegíveis, liberadas por ausência, ofertas emitidas/aceitas/expiradas, encaixes efetivamente reservados e concluídos separadamente; ocupação recuperada = interseção do intervalo efetivamente aproveitado com a janela liberada, por recurso, sem dupla contagem; no-show conforme política anterior; taxa de aproveitamento = janelas liberadas com encaixe efetivo / janelas liberadas elegíveis; denominador zero N/A. Receita requer fonte financeira e não integra MVP.

Revisão dos 72 critérios: reavaliar B01–B12 afetados. Sem alterar o padrão, nem marcar critérios aprovados por mera existência de documento. Aceite do laboratório: executar domínio e API/UI reais, testar todos os caminhos aplicáveis, registrar PASS/FAIL/SKIP por perfil e SHA, mostrar limitações. Aceite integrado: adapters reais, migrações/constraints, IAM e contratos, corrida, idempotência, restart, restauração, métricas e autorização; nenhuma produção com fake habilitado. Não há planejamento, cronograma, deploy nem resultados de teste executado neste caderno.
