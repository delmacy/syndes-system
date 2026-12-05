# FO-06 — Block Shell e integração com o Core Host

Estado: As-Designed candidato. Aprovação de direção arquitetural pelo proprietário; não é implementação, autorização de deploy ou G00 homologado. Fonte dos registros: BLOCK-SHELL-v0.5.json. Complementa o ADR-COMPOSICAO-MODULAR-CORE-20261111 sem revogá-lo.

## BSH-FO-06-001:BLOCK-SHELL
<!-- DESIGN: id=FIG-FO06-BSH-01; mode=editorial; output=svg; asset=assets/svg/overview/fig-fo06-bsh-01-shell.svg; source=BLOCK-SHELL-v0.5.json -->
Cápsula lógica de execução/composição por bloco, sobre infraestrutura reutilizável do Core. Core Host autentica, resolve escopo, seleciona composição confiável e injeta portas. Block Shell distribui contexto imutável e capacidades restritas aos módulos. Não é barreira de segurança entre código não confiável no mesmo processo, servidor IAM próprio, nova sessão, novo banco ou container. A autorização específica permanece obrigatória. O código observado já dispõe de CoreKernel.execute/executeModule, TenancyPort, AuthorizationPort, ModuleAccessPort, ModuleRegistry, SyndesPlugin e TrustedTenantTransactionProvider. executeModule verifica membership, autorização do recurso e acesso ao módulo; não substituir essa garantia por cache de UI. ModuleRegistry exige IDs de runtime minúsculos, versões SemVer e dependências acíclicas; schema por definição não pode ser duplicado. A composição scheduling é candidata; os nove IDs documentais são módulos lógicos, não nove plugins registrados automaticamente. BlockRuntime e seus quatro contextos ainda não existem como API comprovada.

## Contextos e cache
<!-- DESIGN: id=FIG-FO06-BSH-02; mode=editorial; output=svg; asset=assets/svg/overview/fig-fo06-bsh-02-contextos.svg; source=BLOCK-SHELL-v0.5.json -->
### CTX-FO-06-01:BLOCK-RUNTIME — BlockRuntimeContext
Vida: Instância do host / composição do bloco. Conteúdo: Manifesto confiável, versões, bindings de portas, configuração estrutural; sem ator, tenant ativo ou transação. Origem: Core Host, composição estática. Regra: Imutável; validar dependências e falhar na inicialização se indispensáveis ausentes.

### CTX-FO-06-02:TENANT-SCOPE — TenantContext
Vida: Escopo tenant/org/workspace autorizado. Conteúdo: Identificadores de escopo verificados, entitlement/estado instalado, revisões de configuração e política; cache segmentado. Origem: TenancyPort, ModuleAccessPort e providers do host. Regra: Não confundir cache de metadados com autorização; negar se escopo ou elegibilidade indeterminados.

### CTX-FO-06-03:ACTOR-REQUEST — ActorContext
Vida: Requisição ou execução de job. Conteúdo: Actor id/kind, escopo autorizado, atributos mínimos, validade, correlação; nunca token/segredo em evento ou cache compartilhado. Origem: Adaptador autenticador confiável do host; identidade de serviço para jobs. Regra: Readonly por requisição; proibir estado global do ator. Verificar validade e revogação conforme política.

### CTX-FO-06-04:OPERATION — OperationContext
Vida: Comando/consulta individual. Conteúdo: Ação e recurso, decisão de acesso específica, revision, correlationId, chave idempotente quando aplicável, lease transacional quando necessária. Origem: CoreKernel.executeModule ou caminho autorizado equivalente; UoW do host. Regra: Reavaliar quando ação/recurso/escopo mudar; transação pinada apenas durante operação; não propagar capacidade irrestrita.

Pré-carregar bindings/configuração estrutural na instância; resolver metadados por escopo verificado. Cache de entitlement/config/política com chave incluindo tenant, org/workspace aplicável, versão e tipo; autorização cacheada, se aprovada, inclui ator, ação, recurso, escopo, revisão e validade, nunca autorização universal. Validar token/credencial na entrada conforme política, não repetir login dentro do comando. Revalidar quando escopo/ação/recurso mudar; diante de expiração/revogação/incerteza negar acesso ou consultar provider confiável. Invalidação versionada após commit de política/entitlement, TTL e SLA a aprovar; não assumir propagação instantânea. Proibir ator mutável singleton, reutilização de transação e cache cruzado entre tenants. Jobs/callbacks usam identidade de serviço autenticada e escopo revalidado; sem sessão original nem tokens em eventos. Contexto de auditoria do autor original não concede autorização ao worker.

## Portas, composição e integração
- PRT-FO-06-01:TENANCY — TenancyPort / escopo operacional. Provedor: Core Kernel + Host. Consumidores: Todos. Verificar acesso e contexto; negar falha, revogação ou escopo indeterminado.
- PRT-FO-06-02:AUTHORIZATION — AuthorizationPort. Provedor: Core Kernel + Host. Consumidores: Todos. Ação/recurso/tenant específicos; reuso local apenas decisão válida e mesma tupla.
- PRT-FO-06-03:ENTITLEMENT — ModuleAccessPort. Provedor: Core Kernel + Control Plane adapter. Consumidores: Todos. Presente no perfil E instalado/ENABLED E autorizado; identidade runtime mapeada ao scheduling.
- PRT-FO-06-04:TENANT-DATA — TrustedTenantDatabaseProvider. Provedor: Host. Consumidores: Módulos com persistência. Banco canônico selecionado pelo host, nunca DSN do cliente.
- PRT-FO-06-05:TRANSACTION — TrustedTenantTransactionProvider. Provedor: Host. Consumidores: Booking / Attendance / Waitlist / Configuration. Lease pinada e commit atômico; não presumir atomicidade distribuída.
- PRT-FO-06-06:CONFIG-POLICY — Configuração e revisão. Provedor: Configuration + Host. Consumidores: Todos conforme política. Snapshots versionados; publicação atômica; invalidar cache afetado.
- PRT-FO-06-07:EVENTS — Outbox / eventos. Provedor: Host + autoridade de domínio. Consumidores: Booking / Reminder / Confirmation / Attendance / Waitlist. Outbox no mesmo commit; consumidor idempotente, revisão e identidade de serviço.
- PRT-FO-06-08:CLOCK-JOBS — Relógio / scheduler. Provedor: Host / adapter candidato. Consumidores: Availability / Reminder / Confirmation / Attendance / Waitlist. UTC, zona IANA, lease/fencing, ownership de jobs; sem sessão do operador.
- PRT-FO-06-09:CUSTOMER — Referência de consumidor FO-02. Provedor: CRM / contrato a reconciliar. Consumidores: Resource/Booking/Waitlist conforme referência. Sem duplicar CRM; indisponibilidade explícita.
- PRT-FO-06-10:SERVICE — Catálogo de serviço FO-05. Provedor: Catálogo / contrato a reconciliar. Consumidores: Resource / Availability / Booking / Waitlist. Validar serviço e duração; indisponibilidade explícita.
- PRT-FO-06-11:NOTIFICATION — Notificação FO-01. Provedor: Canal / contrato a reconciliar. Consumidores: Reminder / Confirmation / Waitlist conforme fluxo. Efeito externo assíncrono; falha não cancela reserva.
- PRT-FO-06-12:TELEMETRY — Logger / métricas / traces. Provedor: Host / adapter candidato. Consumidores: Todos. Correlação sem segredo/PII; revisão, latência e falha; sem logs de tokens.

## Encaixe dos módulos
### MOD-FO-06-01:RESOURCE
Autoridade: Recursos/profissionais e vínculo de serviço.
Portas candidatas: PRT-FO-06-01, PRT-FO-06-02, PRT-FO-06-03, PRT-FO-06-04, PRT-FO-06-06, PRT-FO-06-09, PRT-FO-06-10, PRT-FO-06-12.
Consultar escopo e elegibilidade; não assumir identidade do profissional. Falhas: Nega escopo inválido; indisponibilidade externa explícita.

### MOD-FO-06-02:AVAILABILITY
Autoridade: Regras, bloqueios e intervalos candidatos.
Portas candidatas: PRT-FO-06-01, PRT-FO-06-02, PRT-FO-06-03, PRT-FO-06-04, PRT-FO-06-06, PRT-FO-06-08, PRT-FO-06-10, PRT-FO-06-12.
Usa relógio/zona e leitura de ocupação por porta Booking; consulta não reserva. Falhas: Sem dados confiáveis, não promete horário.

### MOD-FO-06-03:BOOKING
Autoridade: Autoridade da ocupação, revisão e idempotência.
Portas candidatas: PRT-FO-06-01, PRT-FO-06-02, PRT-FO-06-03, PRT-FO-06-04, PRT-FO-06-05, PRT-FO-06-06, PRT-FO-06-07, PRT-FO-06-08, PRT-FO-06-09, PRT-FO-06-10, PRT-FO-06-12.
Revalidar recurso, política e intervalo na UoW; resultado e outbox atômicos. Falhas: Conflito não grava; UNKNOWN reconcilia pela chave; original preservado.

### MOD-FO-06-04:POLICY
Autoridade: Avaliação de política publicada.
Portas candidatas: PRT-FO-06-01, PRT-FO-06-02, PRT-FO-06-03, PRT-FO-06-06, PRT-FO-06-08, PRT-FO-06-12.
Recebe contexto e snapshot versionado; retorna decisão, não mutação. Falhas: Política ausente/indeterminada não concede permissão.

### MOD-FO-06-05:CONFIGURATION
Autoridade: Draft, validação e publicação de revisões.
Portas candidatas: PRT-FO-06-01, PRT-FO-06-02, PRT-FO-06-03, PRT-FO-06-04, PRT-FO-06-05, PRT-FO-06-06, PRT-FO-06-12.
Validar versão esperada e autorização de gestor; publicar e invalidar cache após commit. Falhas: Falha mantém rascunho e versão publicada anterior.

### MOD-FO-06-06:REMINDER
Autoridade: Planejar e reconciliar despachos.
Portas candidatas: PRT-FO-06-01, PRT-FO-06-02, PRT-FO-06-03, PRT-FO-06-04, PRT-FO-06-06, PRT-FO-06-07, PRT-FO-06-08, PRT-FO-06-11, PRT-FO-06-12.
Worker autenticado como serviço; revalidar revisão, janela e habilitação antes de enviar. Falhas: Falha de canal não cancela; suprimir jobs obsoletos.

### MOD-FO-06-07:CONFIRMATION
Autoridade: Intenção por reserva e revisão.
Portas candidatas: PRT-FO-06-01, PRT-FO-06-02, PRT-FO-06-03, PRT-FO-06-04, PRT-FO-06-06, PRT-FO-06-07, PRT-FO-06-08, PRT-FO-06-11, PRT-FO-06-12.
Callback autenticado e correlacionado; deduplicar; sem confiar no ator do payload. Falhas: Resposta antiga/expirada não muda reserva; silêncio não é ausência.

### MOD-FO-06-08:ATTENDANCE
Autoridade: Check-in e classificação por revisão.
Portas candidatas: PRT-FO-06-01, PRT-FO-06-02, PRT-FO-06-03, PRT-FO-06-04, PRT-FO-06-05, PRT-FO-06-06, PRT-FO-06-07, PRT-FO-06-08, PRT-FO-06-12.
Ator operador/serviço autorizado; serializar com Booking e liberação quando necessário. Falhas: Chegada tardia não restaura ocupação liberada.

### MOD-FO-06-09:WAITLIST
Autoridade: Interesse, oferta e otimização.
Portas candidatas: PRT-FO-06-01, PRT-FO-06-02, PRT-FO-06-03, PRT-FO-06-04, PRT-FO-06-05, PRT-FO-06-06, PRT-FO-06-07, PRT-FO-06-08, PRT-FO-06-09, PRT-FO-06-10, PRT-FO-06-11, PRT-FO-06-12.
Aceite por CTR-002/Booking e UoW conjunta; job/atendimento com identidade própria. Falhas: Oferta não bloqueia; corrida/expiração não cria reserva falsa.

## BMF-FO-06-001:BLOCK-MANIFEST e ciclo de vida
<!-- DESIGN: id=FIG-FO06-BSH-03; mode=editorial; output=svg; asset=assets/svg/overview/fig-fo06-bsh-03-lifecycle.svg; source=BLOCK-SHELL-v0.5.json -->
Manifesto candidato declara blockId; runtimeModuleIdCandidate; release/digest; logical modules and versions; trusted package dependency graph; required ports; permissions and resource namespace; migrations and schema compatibility; events and workers ownership; config schema/secret references; health/readiness. Exclui actor; credentials; DSN supplied by user; tenant data; transaction lease. Startup: verificar perfil, versões, dependências, migrations compatíveis e bindings obrigatórios; registrar composição confiável; inicializar em ordem determinística; readiness somente após sucesso. Requisição: autenticar no host, verificar tenant, entitlement e ação/recurso, criar contextos e executar comando; chamadas internas usam portas e contexto restrito; novos recursos exigem avaliação; finalizar UoW e contexto. Shutdown: impedir novos trabalhos, drenar/encerrar operações e leases com segurança; jobs retomam com chave, fencing e autorização atual. Desativação/atualização do tenant invalida metadados, bloqueia novas operações conforme política e reconcilia trabalhos pendentes. Sem rollback destrutivo presumido. Operação do host não cria direito automático por estar instalado.

## Provedor e consumidor — uma única verdade
FO-06 declara demanda e contrato; futura documentação Backend/Core referencia o mesmo registro por ID, preenche oferta concreta, binding, versão, evidência e lacuna. Não duplicar autoridade. Estados: DEMAND_CANDIDATE, BINDING_PENDING, VERIFIED apenas com prova; nenhuma oferta homologada nesta revisão. Matriz cruzada com os demais blocos a construir. A infraestrutura física e perfis continuam sujeitos ao ADR vigente.

## Qualidade e sustentação
- startup dependency missing/cycle/version incompatible -> not ready
- tenant A/B and actor A/B simultaneous -> no context leak
- tenant/actor/entitlement denied or uncertain -> no handler/effect
- same authenticated request across modules -> no repeated credential authentication; per-action authorization still required
- revocation/config revision change -> invalidation and re-evaluation; no stale grants
- callback/job -> service identity, tenant scope, fresh entitlement, current revision and fencing
- transaction rollback/replay/restart -> original guarantees; no external I/O in UoW
- profile without required capability -> explicit unavailable; no fake production
Casos complementares candidatos dos gates existentes (G06 lab, G07 real). Não alocar novos TST/TASK sem reconciliação. Telemetria: correlação, revisões, decisão/latência, falha de provider, cache hit/miss e job fencing, sem segredos/PII. Sem SLO/TTL inventados.

## Pendências
- ADR for BlockRuntime placement and typed context; no new framework dependency
- Map document block/module IDs to actual trusted plugin ID and permission namespace
- Policy TTL, revision/invalidation transport and revocation SLA (no values approved)
- Confirm concrete host adapters, route/HTTP DTO schemas, worker lease/fence, ownership and deployment
- Prove G06 lab then G07 real integration; no runtime claim
