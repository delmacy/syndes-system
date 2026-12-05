# FO-06 — Fichas de engenharia por módulo v0.5

04/12/2026. As-Designed candidato; G00 pendente. Referências geradas a partir de MODULAR-REGISTRY-v0.5.json, RASTREABILIDADE-RF-TST-v0.5.json e RASTREABILIDADE-TASKS-v0.5.json. As fichas não alteram regras canônicas anteriores; divergências exigem reconciliação. Nenhum pacote publicado, código testado ou deploy declarado. Os vínculos de tarefas são escopos de impacto, não autorização de modificar todos os pacotes.

## MOD-FO-06-01 — resource
<!-- DESIGN: mode=editorial; source=BLOCK-SHELL-v0.5.json; intent=encaixe no host, contexto e portas; focus=MOD-FO-06-01 -->
Integração com o host: consultar [Block Shell](INTEGRACAO-BLOCK-SHELL-v0.5.md) e a entrada MOD-FO-06-01 em BLOCK-SHELL-v0.5.json.

<!-- DESIGN: mode=editorial; source=COMPOSICAO-INTERNA-v0.5.json; intent=árvore de UI e biblioteca por módulo; focus=MOD-FO-06-01 -->
<!-- DESIGN: id=FIG-FO06-M01; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=contexto focal, comportamento, arquitetura e UI; output=svg; asset=assets/svg/modules/mod-01-comportamento.svg; context=assets/svg/modules/mod-01-contexto.svg -->

### V01 — Negócio

**INFRASTRUCTURE — Infraestrutura (candidato):** Disponibilidade de recursos e profissionais; publicação consistente. Fonte: [INF-DEM-FO-06-01](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Responsabilidade: Recursos exclusivos e profissionais. Atores: Gestor/operador autorizado. Limite: Gestor publica somente configuração válida; consulta não autoriza reserva.

Requisitos: RF-FO-06-001, RF-FO-06-002, RF-FO-06-006, RF-FO-06-007, RF-FO-06-021.

### V02 — Arquitetura

**INFRASTRUCTURE — Infraestrutura (candidato):** Executar via composição confiável do Core Host; UI quando aplicável no Workspace. Portas e autoridade conforme Block Shell; topologia física não fixada. Fonte: [INF-DEM-FO-06-01](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Autoridade de dados: Resource, vínculo de serviço e referência de profissional; autoridade da identidade permanece externa.
Provedores lógicos: CORE/IAM, FO-05. Consumidores: Availability, Configuration, Booking. Relações via contrato/porta; não equivalem a imports nem acesso direto a tabelas.

```mermaid
flowchart LR
  P["CORE/IAM, FO-05"] --> M["resource"]
  M --> C["Availability, Configuration, Booking"]
```

### V03 — Engenharia

**INFRASTRUCTURE — Infraestrutura (candidato):** Persistir referência e vínculo de serviço sem duplicar identidade; rede para FO-05/FO-02 via contrato. Fonte: [INF-DEM-FO-06-01](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Invariante: Validar escopo, serviço, recurso exclusivo; não duplicar pessoa.

| Pacote candidato | Tipo | Estado |
|---|---|---|
| @syndes/fo06-resource-server | server | não publicado |
| @syndes/fo06-resource-ui | ui | não publicado |

| ID candidato | Símbolo | Pacote |
|---|---|---|
| UI-FO-06-01-01 | ResourceSelector | @syndes/fo06-resource-ui |
| UI-FO-06-01-02 | ResourceEditor | @syndes/fo06-resource-ui |
| CMP-FO-06-01-01 | ResourceService | @syndes/fo06-resource-server |
| CMP-FO-06-01-02 | ResourceRepositoryPort | @syndes/fo06-resource-server |

Paths, exports, assinaturas candidatas e migrações por meta estão em IMPLEMENTACAO-PACOTES, DETALHAMENTO-COMPONENTES e CONTRATOS-DADOS-MIGRACOES; validar semântica antes de implementar. Não inventar classe real a partir de candidato. SDK e contratos de bloco compartilháveis.

### V04 — Design

**INFRASTRUCTURE — Infraestrutura (candidato):** Representar módulo, host, capacidades, fronteiras de confiança e fluxos por porta; nenhuma seta implica serviço independente. Fonte: [INF-DEM-FO-06-01](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 

Especificação de controles, ocorrências de view, eventos, estados e ligação ao processamento: [Views e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md).
ResourceSelector e ResourceEditor; VIEW-005 e seletores da agenda/wizard.
- ResourceSelector: VIEW-FO-06-002, VIEW-FO-06-003, VIEW-FO-06-005, VIEW-FO-06-006; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- ResourceEditor: VIEW-FO-06-005; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.

### V05 — Gerenciamento

**INFRASTRUCTURE — Infraestrutura (candidato):** Vincular às metas, tarefas e gates existentes após análise de impacto; não provisionar antes de aceite; binding e limites pendentes. Fonte: [INF-DEM-FO-06-01](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Grupos EAP: 1.1.1, 1.1.2, 1.1.3, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.3.1, 1.3.2, 1.3.3, 1.3.5, 1.4.1, 1.4.2, 1.4.4, 1.6.2, 1.6.4, 1.7.1, 1.7.2, 1.7.3, 1.7.4. Tasks individuais e precedências em RASTREABILIDADE-TASKS e MATRIZ-METAS; não criar novas tasks por duplicação. Release por pacote após build/teste/aceite; manifesto integrado separado.

### V06 — Qualidade

**INFRASTRUCTURE — Infraestrutura (candidato):** Isolamento de consultas e publicação; falha externa explícita. Fonte: [INF-DEM-FO-06-01](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
| Cenário | Oráculo |
|---|---|
| TST-FO-06-005 | Negado sem alteração/vazamento |
| TST-FO-06-007 | Retoma; sem publicação parcial |
| TST-FO-06-012 | Operação acessível e compreensível |

Todos não executados. Perfis, requisitos e tasks no registro de testes. Cobertura documental não prova conformidade.

### V07 — Operação

**INFRASTRUCTURE — Infraestrutura (candidato):** Proteger referência e monitorar falhas de catálogo/identidade. Fonte: [INF-DEM-FO-06-01](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Sinais de diagnóstico: Disponibilidade de recurso, falha de referência externa; não confundir com ocupação. Versão, digest, migração, perfil, evidência e responsável a preencher no As-Built. Correção exige análise de consumidores, regressão, publicação e composição homologada. Sem rollback destrutivo presumido.

## MOD-FO-06-02 — availability
<!-- DESIGN: mode=editorial; source=BLOCK-SHELL-v0.5.json; intent=encaixe no host, contexto e portas; focus=MOD-FO-06-02 -->
Integração com o host: consultar [Block Shell](INTEGRACAO-BLOCK-SHELL-v0.5.md) e a entrada MOD-FO-06-02 em BLOCK-SHELL-v0.5.json.

<!-- DESIGN: mode=editorial; source=COMPOSICAO-INTERNA-v0.5.json; intent=árvore de UI e biblioteca por módulo; focus=MOD-FO-06-02 -->
<!-- DESIGN: id=FIG-FO06-M02; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=contexto focal, comportamento, arquitetura e UI; output=svg; asset=assets/svg/modules/mod-02-comportamento.svg; context=assets/svg/modules/mod-02-contexto.svg -->

### V01 — Negócio

**INFRASTRUCTURE — Infraestrutura (candidato):** Consultar janelas sem prometer reserva. Fonte: [INF-DEM-FO-06-02](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Responsabilidade: Disponibilidade e bloqueios. Atores: Operador/consumidor via canal autorizado. Limite: Calendário de recursos individuais; projeção consolidada autorizada.

Requisitos: RF-FO-06-001, RF-FO-06-002, RF-FO-06-003, RF-FO-06-005, RF-FO-06-006, RF-FO-06-007, RF-FO-06-021.

### V02 — Arquitetura

**INFRASTRUCTURE — Infraestrutura (candidato):** Executar via composição confiável do Core Host; UI quando aplicável no Workspace. Portas e autoridade conforme Block Shell; topologia física não fixada. Fonte: [INF-DEM-FO-06-02](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Autoridade de dados: Regras e exceções de disponibilidade; não possui ocupação.
Provedores lógicos: Resource, Policy, projeção Booking. Consumidores: Booking, Waitlist, Configuration. Relações via contrato/porta; não equivalem a imports nem acesso direto a tabelas.

```mermaid
flowchart LR
  P["Resource, Policy, projeção Booking"] --> M["availability"]
  M --> C["Booking, Waitlist, Configuration"]
```

### V03 — Engenharia

**INFRASTRUCTURE — Infraestrutura (candidato):** Leitura consistente de bloqueios e ocupação autorizada; relógio confiável e timezone; cache só derivado. Fonte: [INF-DEM-FO-06-02](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Invariante: Calcular janela por recurso e zona, compatibilidade, bloqueios; consulta não garante reserva.

| Pacote candidato | Tipo | Estado |
|---|---|---|
| @syndes/fo06-availability-server | server | não publicado |
| @syndes/fo06-availability-ui | ui | não publicado |

| ID candidato | Símbolo | Pacote |
|---|---|---|
| UI-FO-06-02-01 | AvailabilityGrid | @syndes/fo06-availability-ui |
| UI-FO-06-02-02 | AvailabilityRulesEditor | @syndes/fo06-availability-ui |
| UI-FO-06-02-03 | BlockEditor | @syndes/fo06-availability-ui |
| CMP-FO-06-02-01 | AvailabilityService | @syndes/fo06-availability-server |
| CMP-FO-06-02-02 | AvailabilityRepositoryPort | @syndes/fo06-availability-server |
| UI-FO-06-02-04 | AvailabilitySummary | @syndes/fo06-availability-ui |

Paths, exports, assinaturas candidatas e migrações por meta estão em IMPLEMENTACAO-PACOTES, DETALHAMENTO-COMPONENTES e CONTRATOS-DADOS-MIGRACOES; validar semântica antes de implementar. Não inventar classe real a partir de candidato. SDK e contratos de bloco compartilháveis.

### V04 — Design

**INFRASTRUCTURE — Infraestrutura (candidato):** Representar módulo, host, capacidades, fronteiras de confiança e fluxos por porta; nenhuma seta implica serviço independente. Fonte: [INF-DEM-FO-06-02](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 

Especificação de controles, ocorrências de view, eventos, estados e ligação ao processamento: [Views e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md).
AvailabilityGrid, AvailabilityRulesEditor, BlockEditor.
- AvailabilityGrid: VIEW-FO-06-002, VIEW-FO-06-003; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- AvailabilityRulesEditor: VIEW-FO-06-005, VIEW-FO-06-006; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- BlockEditor: VIEW-FO-06-005; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.

- AvailabilitySummary: VIEW-FO-06-001; Projetar disponibilidade e bloqueios autorizados.

### V05 — Gerenciamento

**INFRASTRUCTURE — Infraestrutura (candidato):** Vincular às metas, tarefas e gates existentes após análise de impacto; não provisionar antes de aceite; binding e limites pendentes. Fonte: [INF-DEM-FO-06-02](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Grupos EAP: 1.1.1, 1.1.2, 1.1.3, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.3.2, 1.3.3, 1.3.4, 1.3.5, 1.4.1, 1.4.2, 1.4.4, 1.6.2, 1.6.4, 1.7.1, 1.7.2, 1.7.3, 1.7.4. Tasks individuais e precedências em RASTREABILIDADE-TASKS e MATRIZ-METAS; não criar novas tasks por duplicação. Release por pacote após build/teste/aceite; manifesto integrado separado.

### V06 — Qualidade

**INFRASTRUCTURE — Infraestrutura (candidato):** Consulta sob carga, isolamento, revisão e bloqueios; dado indeterminado não promete horário. Fonte: [INF-DEM-FO-06-02](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
| Cenário | Oráculo |
|---|---|
| TST-FO-06-005 | Negado sem alteração/vazamento |
| TST-FO-06-007 | Retoma; sem publicação parcial |
| TST-FO-06-008 | Ambiente/meta definidos e evidência |
| TST-FO-06-011 | Erro explícito, sem reserva falsa |
| TST-FO-06-012 | Operação acessível e compreensível |
| TST-FO-06-027 | 15/20 cabem; 30 não; revalida |

Todos não executados. Perfis, requisitos e tasks no registro de testes. Cobertura documental não prova conformidade.

### V07 — Operação

**INFRASTRUCTURE — Infraestrutura (candidato):** Latência de consulta, dependências e dados obsoletos. Fonte: [INF-DEM-FO-06-02](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Sinais de diagnóstico: Latência de consulta, conflitos e indisponibilidade de dependência. Versão, digest, migração, perfil, evidência e responsável a preencher no As-Built. Correção exige análise de consumidores, regressão, publicação e composição homologada. Sem rollback destrutivo presumido.

## MOD-FO-06-03 — booking
<!-- DESIGN: mode=editorial; source=BLOCK-SHELL-v0.5.json; intent=encaixe no host, contexto e portas; focus=MOD-FO-06-03 -->
Integração com o host: consultar [Block Shell](INTEGRACAO-BLOCK-SHELL-v0.5.md) e a entrada MOD-FO-06-03 em BLOCK-SHELL-v0.5.json.

<!-- DESIGN: mode=editorial; source=COMPOSICAO-INTERNA-v0.5.json; intent=árvore de UI e biblioteca por módulo; focus=MOD-FO-06-03 -->
<!-- DESIGN: id=FIG-FO06-M03; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=contexto focal, comportamento, arquitetura e UI; output=svg; asset=assets/svg/modules/mod-03-comportamento.svg; context=assets/svg/modules/mod-03-contexto.svg -->

### V01 — Negócio

**INFRASTRUCTURE — Infraestrutura (candidato):** Impedir sobreposição, preservar reserva original e resultado idempotente. Fonte: [INF-DEM-FO-06-03](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Responsabilidade: Reservas e autoridade da ocupação. Atores: Operador/consumidor/worker autorizado. Limite: Não liberar por silêncio sem política; coordenação 03/08/09 na mesma UoW quando aplicável.

Requisitos: RF-FO-06-003, RF-FO-06-004, RF-FO-06-005, RF-FO-06-006, RF-FO-06-008, RF-FO-06-009, RF-FO-06-011, RF-FO-06-012, RF-FO-06-013, RF-FO-06-014, RF-FO-06-016, RF-FO-06-018, RF-FO-06-019, RF-FO-06-022, RF-FO-06-023.

### V02 — Arquitetura

**INFRASTRUCTURE — Infraestrutura (candidato):** Executar via composição confiável do Core Host; UI quando aplicável no Workspace. Portas e autoridade conforme Block Shell; topologia física não fixada. Fonte: [INF-DEM-FO-06-03](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Autoridade de dados: Booking, histórico da ocupação, revisão e resultado idempotente; autoridade exclusiva de ocupação.
Provedores lógicos: Availability, Policy, CORE/UoW/outbox, FO-02/05. Consumidores: Confirmation, Attendance, Reminder, Waitlist, UI. Relações via contrato/porta; não equivalem a imports nem acesso direto a tabelas.

```mermaid
flowchart LR
  P["Availability, Policy, CORE/UoW/outbox, FO-02/05"] --> M["booking"]
  M --> C["Confirmation, Attendance, Reminder, Waitlist, UI"]
```

### V03 — Engenharia

**INFRASTRUCTURE — Infraestrutura (candidato):** UoW com lease fixada e persistência de ocupação, revisão, resultado e outbox; sem I/O externo no commit; relógio quando aplicável. Fonte: [INF-DEM-FO-06-03](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Invariante: Revalidar intervalo no commit; impedir sobreposição; preservar original se reagendamento falhar; mesma chave/fingerprint para UNKNOWN.

| Pacote candidato | Tipo | Estado |
|---|---|---|
| @syndes/fo06-booking-server | server | não publicado |
| @syndes/fo06-booking-ui | ui | não publicado |

| ID candidato | Símbolo | Pacote |
|---|---|---|
| UI-FO-06-03-01 | BookingCalendar | @syndes/fo06-booking-ui |
| UI-FO-06-03-02 | BookingCard | @syndes/fo06-booking-ui |
| UI-FO-06-03-03 | BookingForm | @syndes/fo06-booking-ui |
| UI-FO-06-03-04 | RescheduleDialog | @syndes/fo06-booking-ui |
| UI-FO-06-03-05 | CancelBookingDialog | @syndes/fo06-booking-ui |
| UI-FO-06-03-06 | BookingDetails | @syndes/fo06-booking-ui |
| CMP-FO-06-03-01 | BookingService | @syndes/fo06-booking-server |
| CMP-FO-06-03-02 | BookingRepositoryPort | @syndes/fo06-booking-server |
| UI-FO-06-03-07 | OccupancySummary | @syndes/fo06-booking-ui |
| UI-FO-06-03-08 | BookingPartyFields | @syndes/fo06-booking-ui |
| UI-FO-06-03-09 | BookingLookup | @syndes/fo06-booking-ui |

Paths, exports, assinaturas candidatas e migrações por meta estão em IMPLEMENTACAO-PACOTES, DETALHAMENTO-COMPONENTES e CONTRATOS-DADOS-MIGRACOES; validar semântica antes de implementar. Não inventar classe real a partir de candidato. SDK e contratos de bloco compartilháveis.

### V04 — Design

**INFRASTRUCTURE — Infraestrutura (candidato):** Representar módulo, host, capacidades, fronteiras de confiança e fluxos por porta; nenhuma seta implica serviço independente. Fonte: [INF-DEM-FO-06-03](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 

Especificação de controles, ocorrências de view, eventos, estados e ligação ao processamento: [Views e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md).
Calendário, cartões, formulário, reagendamento, cancelamento e detalhes.
- BookingCalendar: VIEW-FO-06-002; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- BookingCard: VIEW-FO-06-002; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- BookingForm: VIEW-FO-06-003; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- RescheduleDialog: VIEW-FO-06-002, VIEW-FO-06-004; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- CancelBookingDialog: VIEW-FO-06-004; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- BookingDetails: VIEW-FO-06-004; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.

- OccupancySummary: VIEW-FO-06-001, VIEW-FO-06-010; Projetar ocupação e denominador por recurso/período; não calcular receita.
- BookingPartyFields: VIEW-FO-06-003; Selecionar referências de consumidor e serviço via portas FO-02/05; não duplicar cadastros.
- BookingLookup: VIEW-FO-06-008; Consultar reserva autorizada para identificar check-in, sem registrar chegada.

### V05 — Gerenciamento

**INFRASTRUCTURE — Infraestrutura (candidato):** Vincular às metas, tarefas e gates existentes após análise de impacto; não provisionar antes de aceite; binding e limites pendentes. Fonte: [INF-DEM-FO-06-03](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Grupos EAP: 1.1.1, 1.1.2, 1.1.3, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.3.4, 1.3.5, 1.4.1, 1.4.2, 1.4.3, 1.4.4, 1.5.1, 1.5.2, 1.5.3, 1.5.4, 1.6.1, 1.6.3, 1.6.4, 1.7.1, 1.7.2, 1.7.3, 1.7.4. Tasks individuais e precedências em RASTREABILIDADE-TASKS e MATRIZ-METAS; não criar novas tasks por duplicação. Release por pacote após build/teste/aceite; manifesto integrado separado.

### V06 — Qualidade

**INFRASTRUCTURE — Infraestrutura (candidato):** Concorrência real, rollback, timeout pós-commit, restart e restauração; L4/L5 para durabilidade. Fonte: [INF-DEM-FO-06-03](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
| Cenário | Oráculo |
|---|---|
| TST-FO-06-001 | Uma reserva, histórico e resultado coerentes |
| TST-FO-06-002 | No máximo uma ativa no intervalo |
| TST-FO-06-003 | Mesmo resultado; conteúdo diferente rejeitado |
| TST-FO-06-004 | Original preservado |
| TST-FO-06-005 | Negado sem alteração/vazamento |
| TST-FO-06-006 | Commit único; falha de envio não desfaz |
| TST-FO-06-009 | Falha visível, reserva preservada |
| TST-FO-06-010 | Histórico e autorização |
| TST-FO-06-011 | Erro explícito, sem reserva falsa |
| TST-FO-06-012 | Operação acessível e compreensível |
| TST-FO-06-014 | Reconciliar; reserva preservada |
| TST-FO-06-015 | Um efeito válido; antigo não altera |
| TST-FO-06-016 | Reserva mantida até comando válido |
| TST-FO-06-017 | Intenção distinta; estado único |
| TST-FO-06-018 | Suprime futuro; resposta velha rejeitada |
| TST-FO-06-019 | Negar sem vazamento |
| TST-FO-06-023 | Não liberar sem condições |
| TST-FO-06-024 | Antes não; no limite só elegível |
| TST-FO-06-025 | Um efeito compatível; sem reocupação |
| TST-FO-06-029 | No máximo uma reserva nova |
| TST-FO-06-030 | Rejeitar inválida; replay seguro |
| TST-FO-06-031 | Mesma chave; nenhuma duplicação |
| TST-FO-06-032 | Nova opção sem sobreposição |
| TST-FO-06-033 | Suprimir obsoleto, sem resposta falsa |
| TST-FO-06-034 | Negar na ação; fake não produtivo |
| TST-FO-06-035 | Só commits; não dupla contagem |
| TST-FO-06-036 | Teclado, estados e UNKNOWN legíveis |

Todos não executados. Perfis, requisitos e tasks no registro de testes. Cobertura documental não prova conformidade.

### V07 — Operação

**INFRASTRUCTURE — Infraestrutura (candidato):** Monitorar conflitos, UNKNOWN, latência e replay; reconciliar pela chave original. Fonte: [INF-DEM-FO-06-03](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Sinais de diagnóstico: Conflito, falha transacional, revisão obsoleta, atraso outbox, tempo de commit. Versão, digest, migração, perfil, evidência e responsável a preencher no As-Built. Correção exige análise de consumidores, regressão, publicação e composição homologada. Sem rollback destrutivo presumido.

## MOD-FO-06-04 — policy
<!-- DESIGN: mode=editorial; source=BLOCK-SHELL-v0.5.json; intent=encaixe no host, contexto e portas; focus=MOD-FO-06-04 -->
Integração com o host: consultar [Block Shell](INTEGRACAO-BLOCK-SHELL-v0.5.md) e a entrada MOD-FO-06-04 em BLOCK-SHELL-v0.5.json.

<!-- DESIGN: mode=editorial; source=COMPOSICAO-INTERNA-v0.5.json; intent=árvore de UI e biblioteca por módulo; focus=MOD-FO-06-04 -->
<!-- DESIGN: id=FIG-FO06-M04; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=contexto focal, comportamento, arquitetura e UI; output=svg; asset=assets/svg/modules/mod-04-comportamento.svg; context=assets/svg/modules/mod-04-contexto.svg -->

### V01 — Negócio

**INFRASTRUCTURE — Infraestrutura (candidato):** Avaliar exclusivamente política vigente; negar se indeterminada. Fonte: [INF-DEM-FO-06-04](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Responsabilidade: Políticas e elegibilidade. Atores: Gestor define; domínio avalia. Limite: Tolerâncias e prioridades sem defaults inventados; configuração não equivale a autorização.

Requisitos: RF-FO-06-002, RF-FO-06-003, RF-FO-06-004, RF-FO-06-005, RF-FO-06-007, RF-FO-06-010, RF-FO-06-014, RF-FO-06-017, RF-FO-06-018, RF-FO-06-019, RF-FO-06-021.

### V02 — Arquitetura

**INFRASTRUCTURE — Infraestrutura (candidato):** Executar via composição confiável do Core Host; UI quando aplicável no Workspace. Portas e autoridade conforme Block Shell; topologia física não fixada. Fonte: [INF-DEM-FO-06-04](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Autoridade de dados: Políticas vigentes e critérios de decisão; publicação pertence a Configuration.
Provedores lógicos: Configuração publicada, contexto e clock. Consumidores: Availability, Booking, Confirmation, Attendance, Waitlist. Relações via contrato/porta; não equivalem a imports nem acesso direto a tabelas.

```mermaid
flowchart LR
  P["Configuração publicada, contexto e clock"] --> M["policy"]
  M --> C["Availability, Booking, Confirmation, Attendance, Waitlist"]
```

### V03 — Engenharia

**INFRASTRUCTURE — Infraestrutura (candidato):** Snapshot versionado e relógio; módulo não exige banco próprio nem cache distribuído. Fonte: [INF-DEM-FO-06-04](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Invariante: Negar por padrão, avaliar vigência e elegibilidade sem mutação de reservas.

| Pacote candidato | Tipo | Estado |
|---|---|---|
| @syndes/fo06-policy-server | server | não publicado |

| ID candidato | Símbolo | Pacote |
|---|---|---|
| CMP-FO-06-04-01 | PolicyEvaluator | @syndes/fo06-policy-server |
| CMP-FO-06-04-02 | SlotOptimizationPolicy | @syndes/fo06-policy-server |

Paths, exports, assinaturas candidatas e migrações por meta estão em IMPLEMENTACAO-PACOTES, DETALHAMENTO-COMPONENTES e CONTRATOS-DADOS-MIGRACOES; validar semântica antes de implementar. Não inventar classe real a partir de candidato. SDK e contratos de bloco compartilháveis.

### V04 — Design

**INFRASTRUCTURE — Infraestrutura (candidato):** Representar módulo, host, capacidades, fronteiras de confiança e fluxos por porta; nenhuma seta implica serviço independente. Fonte: [INF-DEM-FO-06-04](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 

Especificação de controles, ocorrências de view, eventos, estados e ligação ao processamento: [Views e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md).
N/A direta: parâmetros exibidos por Configuration; decisões por consumidores.
Não aplicável à UI própria; composição exibe informações e configurações por outros módulos.

### V05 — Gerenciamento

**INFRASTRUCTURE — Infraestrutura (candidato):** Vincular às metas, tarefas e gates existentes após análise de impacto; não provisionar antes de aceite; binding e limites pendentes. Fonte: [INF-DEM-FO-06-04](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Grupos EAP: 1.1.1, 1.1.2, 1.1.3, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.3.2, 1.3.3, 1.3.4, 1.3.5, 1.4.1, 1.4.2, 1.4.4, 1.6.1, 1.6.2, 1.6.4, 1.7.1, 1.7.2, 1.7.3, 1.7.4. Tasks individuais e precedências em RASTREABILIDADE-TASKS e MATRIZ-METAS; não criar novas tasks por duplicação. Release por pacote após build/teste/aceite; manifesto integrado separado.

### V06 — Qualidade

**INFRASTRUCTURE — Infraestrutura (candidato):** Invalidação, revisão e falha segura; sem política antiga concedendo acesso. Fonte: [INF-DEM-FO-06-04](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
| Cenário | Oráculo |
|---|---|
| TST-FO-06-005 | Negado sem alteração/vazamento |
| TST-FO-06-007 | Retoma; sem publicação parcial |
| TST-FO-06-011 | Erro explícito, sem reserva falsa |
| TST-FO-06-021 | Política válida ou supressão |
| TST-FO-06-023 | Não liberar sem condições |
| TST-FO-06-024 | Antes não; no limite só elegível |
| TST-FO-06-027 | 15/20 cabem; 30 não; revalida |
| TST-FO-06-028 | Ordenação determinística |

Todos não executados. Perfis, requisitos e tasks no registro de testes. Cobertura documental não prova conformidade.

### V07 — Operação

**INFRASTRUCTURE — Infraestrutura (candidato):** Monitorar versões, falhas de resolução e deriva temporal. Fonte: [INF-DEM-FO-06-04](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Sinais de diagnóstico: Versão da política e razão da decisão; regra inválida bloqueia ação. Versão, digest, migração, perfil, evidência e responsável a preencher no As-Built. Correção exige análise de consumidores, regressão, publicação e composição homologada. Sem rollback destrutivo presumido.

## MOD-FO-06-05 — configuration
<!-- DESIGN: mode=editorial; source=BLOCK-SHELL-v0.5.json; intent=encaixe no host, contexto e portas; focus=MOD-FO-06-05 -->
Integração com o host: consultar [Block Shell](INTEGRACAO-BLOCK-SHELL-v0.5.md) e a entrada MOD-FO-06-05 em BLOCK-SHELL-v0.5.json.

<!-- DESIGN: mode=editorial; source=COMPOSICAO-INTERNA-v0.5.json; intent=árvore de UI e biblioteca por módulo; focus=MOD-FO-06-05 -->
<!-- DESIGN: id=FIG-FO06-M05; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=contexto focal, comportamento, arquitetura e UI; output=svg; asset=assets/svg/modules/mod-05-comportamento.svg; context=assets/svg/modules/mod-05-contexto.svg -->

### V01 — Negócio

**INFRASTRUCTURE — Infraestrutura (candidato):** Publicar configuração consistente e manter versão anterior em falha. Fonte: [INF-DEM-FO-06-05](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Responsabilidade: Configuração versionada. Atores: Gestor autorizado. Limite: Não definir herança entre workspaces antes de decisão; versões explícitas.

Requisitos: RF-FO-06-001, RF-FO-06-007, RF-FO-06-010, RF-FO-06-017.

### V02 — Arquitetura

**INFRASTRUCTURE — Infraestrutura (candidato):** Executar via composição confiável do Core Host; UI quando aplicável no Workspace. Portas e autoridade conforme Block Shell; topologia física não fixada. Fonte: [INF-DEM-FO-06-05](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Autoridade de dados: Rascunhos, revisão e publicação da configuração; entidades dos módulos permanecem sob seus proprietários.
Provedores lógicos: Resource, Availability, Policy, CORE/IAM. Consumidores: Módulos consumidores de configuração. Relações via contrato/porta; não equivalem a imports nem acesso direto a tabelas.

```mermaid
flowchart LR
  P["Resource, Availability, Policy, CORE/IAM"] --> M["configuration"]
  M --> C["Módulos consumidores de configuração"]
```

### V03 — Engenharia

**INFRASTRUCTURE — Infraestrutura (candidato):** Transação de publicação, revisão e invalidação pós-commit; não depender do cache como fonte. Fonte: [INF-DEM-FO-06-05](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Invariante: Validar, retomar rascunho e publicar sem estado parcial; autorização revalidada.

| Pacote candidato | Tipo | Estado |
|---|---|---|
| @syndes/fo06-configuration-server | server | não publicado |
| @syndes/fo06-configuration-ui | ui | não publicado |

| ID candidato | Símbolo | Pacote |
|---|---|---|
| UI-FO-06-05-01 | ConfigurationWizard | @syndes/fo06-configuration-ui |
| UI-FO-06-05-02 | PolicySettingsForm | @syndes/fo06-configuration-ui |
| UI-FO-06-05-03 | PublishConfigurationDialog | @syndes/fo06-configuration-ui |
| CMP-FO-06-05-01 | ConfigurationService | @syndes/fo06-configuration-server |
| CMP-FO-06-05-02 | ConfigurationRepositoryPort | @syndes/fo06-configuration-server |

Paths, exports, assinaturas candidatas e migrações por meta estão em IMPLEMENTACAO-PACOTES, DETALHAMENTO-COMPONENTES e CONTRATOS-DADOS-MIGRACOES; validar semântica antes de implementar. Não inventar classe real a partir de candidato. SDK e contratos de bloco compartilháveis.

### V04 — Design

**INFRASTRUCTURE — Infraestrutura (candidato):** Representar módulo, host, capacidades, fronteiras de confiança e fluxos por porta; nenhuma seta implica serviço independente. Fonte: [INF-DEM-FO-06-05](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 

Especificação de controles, ocorrências de view, eventos, estados e ligação ao processamento: [Views e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md).
ConfigurationWizard, PolicySettingsForm e PublishConfigurationDialog.
- ConfigurationWizard: VIEW-FO-06-006; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- PolicySettingsForm: VIEW-FO-06-006; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- PublishConfigurationDialog: VIEW-FO-06-006; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.

### V05 — Gerenciamento

**INFRASTRUCTURE — Infraestrutura (candidato):** Vincular às metas, tarefas e gates existentes após análise de impacto; não provisionar antes de aceite; binding e limites pendentes. Fonte: [INF-DEM-FO-06-05](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Grupos EAP: 1.1.1, 1.1.2, 1.1.3, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.3.3, 1.3.5, 1.4.1, 1.4.2, 1.4.4, 1.6.1, 1.6.4, 1.7.1, 1.7.2, 1.7.3, 1.7.4. Tasks individuais e precedências em RASTREABILIDADE-TASKS e MATRIZ-METAS; não criar novas tasks por duplicação. Release por pacote após build/teste/aceite; manifesto integrado separado.

### V06 — Qualidade

**INFRASTRUCTURE — Infraestrutura (candidato):** Conflito de versão, rollback e recuperação; sem publicação parcial. Fonte: [INF-DEM-FO-06-05](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
| Cenário | Oráculo |
|---|---|
| TST-FO-06-005 | Negado sem alteração/vazamento |
| TST-FO-06-007 | Retoma; sem publicação parcial |
| TST-FO-06-012 | Operação acessível e compreensível |
| TST-FO-06-022 | Teclado, rótulo e dados mínimos |
| TST-FO-06-023 | Não liberar sem condições |
| TST-FO-06-034 | Negar na ação; fake não produtivo |
| TST-FO-06-036 | Teclado, estados e UNKNOWN legíveis |

Todos não executados. Perfis, requisitos e tasks no registro de testes. Cobertura documental não prova conformidade.

### V07 — Operação

**INFRASTRUCTURE — Infraestrutura (candidato):** Reconciliar versão publicada e cache, recuperar configuração. Fonte: [INF-DEM-FO-06-05](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Sinais de diagnóstico: Falha de validação/publicação, revisão de configuração e auditoria. Versão, digest, migração, perfil, evidência e responsável a preencher no As-Built. Correção exige análise de consumidores, regressão, publicação e composição homologada. Sem rollback destrutivo presumido.

## MOD-FO-06-06 — reminder
<!-- DESIGN: mode=editorial; source=BLOCK-SHELL-v0.5.json; intent=encaixe no host, contexto e portas; focus=MOD-FO-06-06 -->
Integração com o host: consultar [Block Shell](INTEGRACAO-BLOCK-SHELL-v0.5.md) e a entrada MOD-FO-06-06 em BLOCK-SHELL-v0.5.json.

<!-- DESIGN: mode=editorial; source=COMPOSICAO-INTERNA-v0.5.json; intent=árvore de UI e biblioteca por módulo; focus=MOD-FO-06-06 -->
<!-- DESIGN: id=FIG-FO06-M06; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=contexto focal, comportamento, arquitetura e UI; output=svg; asset=assets/svg/modules/mod-06-comportamento.svg; context=assets/svg/modules/mod-06-contexto.svg -->

### V01 — Negócio

**INFRASTRUCTURE — Infraestrutura (candidato):** Lembretes e reconciliação sem comprometer a reserva. Fonte: [INF-DEM-FO-06-06](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Responsabilidade: Planejamento e reconciliação de lembretes. Atores: Worker/gestor autorizado. Limite: Sem mensagem real no lab; fake deve preservar semântica.

Requisitos: RF-FO-06-008, RF-FO-06-009, RF-FO-06-011, RF-FO-06-015, RF-FO-06-022.

### V02 — Arquitetura

**INFRASTRUCTURE — Infraestrutura (candidato):** Executar via composição confiável do Core Host; UI quando aplicável no Workspace. Portas e autoridade conforme Block Shell; topologia física não fixada. Fonte: [INF-DEM-FO-06-06](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Autoridade de dados: Jobs lógicos e reconciliação de comunicação; FO-01 é autoridade do transporte.
Provedores lógicos: Booking, clock, scheduler/outbox, FO-01. Consumidores: Confirmation e consumidores de status. Relações via contrato/porta; não equivalem a imports nem acesso direto a tabelas.

```mermaid
flowchart LR
  P["Booking, clock, scheduler/outbox, FO-01"] --> M["reminder"]
  M --> C["Confirmation e consumidores de status"]
```

### V03 — Engenharia

**INFRASTRUCTURE — Infraestrutura (candidato):** Job durável, identidade de serviço, clock, outbox e canal FO-01; fencing e deduplicação. Fonte: [INF-DEM-FO-06-06](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Invariante: Revalidar revisão, prazo e habilitação; deduplicar; falha de entrega não cancela reserva.

| Pacote candidato | Tipo | Estado |
|---|---|---|
| @syndes/fo06-reminder-server | server | não publicado |

| ID candidato | Símbolo | Pacote |
|---|---|---|
| CMP-FO-06-06-01 | ReminderPlanner | @syndes/fo06-reminder-server |
| CMP-FO-06-06-02 | ReminderDispatcher | @syndes/fo06-reminder-server |

Paths, exports, assinaturas candidatas e migrações por meta estão em IMPLEMENTACAO-PACOTES, DETALHAMENTO-COMPONENTES e CONTRATOS-DADOS-MIGRACOES; validar semântica antes de implementar. Não inventar classe real a partir de candidato. SDK e contratos de bloco compartilháveis.

### V04 — Design

**INFRASTRUCTURE — Infraestrutura (candidato):** Representar módulo, host, capacidades, fronteiras de confiança e fluxos por porta; nenhuma seta implica serviço independente. Fonte: [INF-DEM-FO-06-06](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 

Especificação de controles, ocorrências de view, eventos, estados e ligação ao processamento: [Views e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md).
N/A direta: status nas vistas Confirmation/Configuration.
Não aplicável à UI própria; composição exibe informações e configurações por outros módulos.

### V05 — Gerenciamento

**INFRASTRUCTURE — Infraestrutura (candidato):** Vincular às metas, tarefas e gates existentes após análise de impacto; não provisionar antes de aceite; binding e limites pendentes. Fonte: [INF-DEM-FO-06-06](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Grupos EAP: 1.1.1, 1.1.2, 1.1.3, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.5.1, 1.5.2, 1.5.4, 1.6.3, 1.6.4, 1.7.1, 1.7.2, 1.7.3, 1.7.4. Tasks individuais e precedências em RASTREABILIDADE-TASKS e MATRIZ-METAS; não criar novas tasks por duplicação. Release por pacote após build/teste/aceite; manifesto integrado separado.

### V06 — Qualidade

**INFRASTRUCTURE — Infraestrutura (candidato):** Atraso, duplicação, canal indisponível, restart e jobs vencidos. Fonte: [INF-DEM-FO-06-06](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
| Cenário | Oráculo |
|---|---|
| TST-FO-06-005 | Negado sem alteração/vazamento |
| TST-FO-06-006 | Commit único; falha de envio não desfaz |
| TST-FO-06-009 | Falha visível, reserva preservada |
| TST-FO-06-013 | 15h/10h; um disparo elegível |
| TST-FO-06-014 | Reconciliar; reserva preservada |
| TST-FO-06-018 | Suprime futuro; resposta velha rejeitada |
| TST-FO-06-021 | Política válida ou supressão |
| TST-FO-06-022 | Teclado, rótulo e dados mínimos |
| TST-FO-06-033 | Suprimir obsoleto, sem resposta falsa |

Todos não executados. Perfis, requisitos e tasks no registro de testes. Cobertura documental não prova conformidade.

### V07 — Operação

**INFRASTRUCTURE — Infraestrutura (candidato):** Backlog, atraso, falha de envio e reconciliação; não cancela reserva. Fonte: [INF-DEM-FO-06-06](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Sinais de diagnóstico: Atraso do worker, tentativa lógica, erro/timeout e callback obsoleto. Versão, digest, migração, perfil, evidência e responsável a preencher no As-Built. Correção exige análise de consumidores, regressão, publicação e composição homologada. Sem rollback destrutivo presumido.

## MOD-FO-06-07 — confirmation
<!-- DESIGN: mode=editorial; source=BLOCK-SHELL-v0.5.json; intent=encaixe no host, contexto e portas; focus=MOD-FO-06-07 -->
Integração com o host: consultar [Block Shell](INTEGRACAO-BLOCK-SHELL-v0.5.md) e a entrada MOD-FO-06-07 em BLOCK-SHELL-v0.5.json.

<!-- DESIGN: mode=editorial; source=COMPOSICAO-INTERNA-v0.5.json; intent=árvore de UI e biblioteca por módulo; focus=MOD-FO-06-07 -->
<!-- DESIGN: id=FIG-FO06-M07; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=contexto focal, comportamento, arquitetura e UI; output=svg; asset=assets/svg/modules/mod-07-comportamento.svg; context=assets/svg/modules/mod-07-contexto.svg -->

### V01 — Negócio

**INFRASTRUCTURE — Infraestrutura (candidato):** Intenção vinculada à revisão, não comparecimento. Fonte: [INF-DEM-FO-06-07](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Responsabilidade: Intenção e revisão. Atores: Consumidor/operador/worker autorizado. Limite: Silêncio não classifica ausência; preservar estado e histórico separados.

Requisitos: RF-FO-06-010, RF-FO-06-011, RF-FO-06-012, RF-FO-06-015, RF-FO-06-018.

### V02 — Arquitetura

**INFRASTRUCTURE — Infraestrutura (candidato):** Executar via composição confiável do Core Host; UI quando aplicável no Workspace. Portas e autoridade conforme Block Shell; topologia física não fixada. Fonte: [INF-DEM-FO-06-07](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Autoridade de dados: Intenção de comparecer, revisão, prazo e vínculo da solicitação; não é presença.
Provedores lógicos: Booking, Reminder, Policy, FO-01. Consumidores: Attendance, Waitlist, composição UI. Relações via contrato/porta; não equivalem a imports nem acesso direto a tabelas.

```mermaid
flowchart LR
  P["Booking, Reminder, Policy, FO-01"] --> M["confirmation"]
  M --> C["Attendance, Waitlist, composição UI"]
```

### V03 — Engenharia

**INFRASTRUCTURE — Infraestrutura (candidato):** Persistência de resposta, callback autenticado, eventos, tempo e correlação; canal quando automatizado. Fonte: [INF-DEM-FO-06-07](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Invariante: Responder uma vez por revisão; recusa segue fluxo autorizado; confirmação válida remove condição antes de liberação.

| Pacote candidato | Tipo | Estado |
|---|---|---|
| @syndes/fo06-confirmation-server | server | não publicado |
| @syndes/fo06-confirmation-ui | ui | não publicado |

| ID candidato | Símbolo | Pacote |
|---|---|---|
| UI-FO-06-07-01 | ConfirmationBadge | @syndes/fo06-confirmation-ui |
| UI-FO-06-07-02 | ConfirmationPanel | @syndes/fo06-confirmation-ui |
| CMP-FO-06-07-01 | ConfirmationPolicy | @syndes/fo06-confirmation-server |
| CMP-FO-06-07-02 | ConfirmationPlanner | @syndes/fo06-confirmation-server |
| CMP-FO-06-07-03 | ConfirmationService | @syndes/fo06-confirmation-server |
| UI-FO-06-07-03 | ConfirmationSummary | @syndes/fo06-confirmation-ui |

Paths, exports, assinaturas candidatas e migrações por meta estão em IMPLEMENTACAO-PACOTES, DETALHAMENTO-COMPONENTES e CONTRATOS-DADOS-MIGRACOES; validar semântica antes de implementar. Não inventar classe real a partir de candidato. SDK e contratos de bloco compartilháveis.

### V04 — Design

**INFRASTRUCTURE — Infraestrutura (candidato):** Representar módulo, host, capacidades, fronteiras de confiança e fluxos por porta; nenhuma seta implica serviço independente. Fonte: [INF-DEM-FO-06-07](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 

Especificação de controles, ocorrências de view, eventos, estados e ligação ao processamento: [Views e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md).
ConfirmationBadge e ConfirmationPanel.
- ConfirmationBadge: VIEW-FO-06-002, VIEW-FO-06-004; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- ConfirmationPanel: VIEW-FO-06-007; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.

- ConfirmationSummary: VIEW-FO-06-001, VIEW-FO-06-010; Projetar intenção e entrega, sem inferir presença.

### V05 — Gerenciamento

**INFRASTRUCTURE — Infraestrutura (candidato):** Vincular às metas, tarefas e gates existentes após análise de impacto; não provisionar antes de aceite; binding e limites pendentes. Fonte: [INF-DEM-FO-06-07](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Grupos EAP: 1.1.1, 1.1.2, 1.1.3, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.5.2, 1.5.4, 1.6.1, 1.6.4, 1.7.1, 1.7.2, 1.7.3, 1.7.4. Tasks individuais e precedências em RASTREABILIDADE-TASKS e MATRIZ-METAS; não criar novas tasks por duplicação. Release por pacote após build/teste/aceite; manifesto integrado separado.

### V06 — Qualidade

**INFRASTRUCTURE — Infraestrutura (candidato):** Replay, expiração, resposta antiga e isolamento; silêncio não é ausência. Fonte: [INF-DEM-FO-06-07](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
| Cenário | Oráculo |
|---|---|
| TST-FO-06-005 | Negado sem alteração/vazamento |
| TST-FO-06-013 | 15h/10h; um disparo elegível |
| TST-FO-06-014 | Reconciliar; reserva preservada |
| TST-FO-06-015 | Um efeito válido; antigo não altera |
| TST-FO-06-016 | Reserva mantida até comando válido |
| TST-FO-06-017 | Intenção distinta; estado único |
| TST-FO-06-018 | Suprime futuro; resposta velha rejeitada |
| TST-FO-06-019 | Negar sem vazamento |
| TST-FO-06-021 | Política válida ou supressão |
| TST-FO-06-022 | Teclado, rótulo e dados mínimos |
| TST-FO-06-023 | Não liberar sem condições |
| TST-FO-06-033 | Suprimir obsoleto, sem resposta falsa |
| TST-FO-06-036 | Teclado, estados e UNKNOWN legíveis |

Todos não executados. Perfis, requisitos e tasks no registro de testes. Cobertura documental não prova conformidade.

### V07 — Operação

**INFRASTRUCTURE — Infraestrutura (candidato):** Acompanhar callbacks, duplicações e expiração sem registrar PII desnecessária. Fonte: [INF-DEM-FO-06-07](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Sinais de diagnóstico: Expiração, intenção obsoleta, falha de entrega, divergência de revisão. Versão, digest, migração, perfil, evidência e responsável a preencher no As-Built. Correção exige análise de consumidores, regressão, publicação e composição homologada. Sem rollback destrutivo presumido.

## MOD-FO-06-08 — attendance
<!-- DESIGN: mode=editorial; source=BLOCK-SHELL-v0.5.json; intent=encaixe no host, contexto e portas; focus=MOD-FO-06-08 -->
Integração com o host: consultar [Block Shell](INTEGRACAO-BLOCK-SHELL-v0.5.md) e a entrada MOD-FO-06-08 em BLOCK-SHELL-v0.5.json.

<!-- DESIGN: mode=editorial; source=COMPOSICAO-INTERNA-v0.5.json; intent=árvore de UI e biblioteca por módulo; focus=MOD-FO-06-08 -->
<!-- DESIGN: id=FIG-FO06-M08; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=contexto focal, comportamento, arquitetura e UI; output=svg; asset=assets/svg/modules/mod-08-comportamento.svg; context=assets/svg/modules/mod-08-contexto.svg -->

### V01 — Negócio

**INFRASTRUCTURE — Infraestrutura (candidato):** Check-in e classificação consistentes com ocupação. Fonte: [INF-DEM-FO-06-08](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Responsabilidade: Chegada e classificação. Atores: Operador autorizado/worker conforme política. Limite: Chegada posterior à liberação não restaura ocupação.

Requisitos: RF-FO-06-013, RF-FO-06-014, RF-FO-06-016, RF-FO-06-019, RF-FO-06-023.

### V02 — Arquitetura

**INFRASTRUCTURE — Infraestrutura (candidato):** Executar via composição confiável do Core Host; UI quando aplicável no Workspace. Portas e autoridade conforme Block Shell; topologia física não fixada. Fonte: [INF-DEM-FO-06-08](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Autoridade de dados: Check-in, classificação de comparecimento e correções; não é autoridade de ocupação.
Provedores lógicos: Booking, Policy, CORE/UoW. Consumidores: Waitlist, projeções e UI. Relações via contrato/porta; não equivalem a imports nem acesso direto a tabelas.

```mermaid
flowchart LR
  P["Booking, Policy, CORE/UoW"] --> M["attendance"]
  M --> C["Waitlist, projeções e UI"]
```

### V03 — Engenharia

**INFRASTRUCTURE — Infraestrutura (candidato):** UoW conjunta com Booking quando aplicável, histórico e clock do servidor; eventos. Fonte: [INF-DEM-FO-06-08](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Invariante: Chegada efetiva, motivo de correção, ausência só conforme regra; corrida com liberação serializada.

| Pacote candidato | Tipo | Estado |
|---|---|---|
| @syndes/fo06-attendance-server | server | não publicado |
| @syndes/fo06-attendance-ui | ui | não publicado |

| ID candidato | Símbolo | Pacote |
|---|---|---|
| UI-FO-06-08-01 | AttendanceBadge | @syndes/fo06-attendance-ui |
| UI-FO-06-08-02 | CheckInAction | @syndes/fo06-attendance-ui |
| UI-FO-06-08-03 | AttendancePanel | @syndes/fo06-attendance-ui |
| CMP-FO-06-08-01 | AttendanceService | @syndes/fo06-attendance-server |
| CMP-FO-06-08-02 | CheckInUseCase | @syndes/fo06-attendance-server |
| UI-FO-06-08-04 | AttendanceSummary | @syndes/fo06-attendance-ui |

Paths, exports, assinaturas candidatas e migrações por meta estão em IMPLEMENTACAO-PACOTES, DETALHAMENTO-COMPONENTES e CONTRATOS-DADOS-MIGRACOES; validar semântica antes de implementar. Não inventar classe real a partir de candidato. SDK e contratos de bloco compartilháveis.

### V04 — Design

**INFRASTRUCTURE — Infraestrutura (candidato):** Representar módulo, host, capacidades, fronteiras de confiança e fluxos por porta; nenhuma seta implica serviço independente. Fonte: [INF-DEM-FO-06-08](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 

Especificação de controles, ocorrências de view, eventos, estados e ligação ao processamento: [Views e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md).
AttendanceBadge, CheckInAction e AttendancePanel.
- AttendanceBadge: VIEW-FO-06-002, VIEW-FO-06-004; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- CheckInAction: VIEW-FO-06-004, VIEW-FO-06-008; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- AttendancePanel: VIEW-FO-06-008; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.

- AttendanceSummary: VIEW-FO-06-001, VIEW-FO-06-010; Exibir classificados, não classificados e denominadores de comparecimento.

### V05 — Gerenciamento

**INFRASTRUCTURE — Infraestrutura (candidato):** Vincular às metas, tarefas e gates existentes após análise de impacto; não provisionar antes de aceite; binding e limites pendentes. Fonte: [INF-DEM-FO-06-08](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Grupos EAP: 1.1.1, 1.1.2, 1.1.3, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.5.3, 1.5.4, 1.6.1, 1.6.4, 1.7.1, 1.7.2, 1.7.3, 1.7.4. Tasks individuais e precedências em RASTREABILIDADE-TASKS e MATRIZ-METAS; não criar novas tasks por duplicação. Release por pacote após build/teste/aceite; manifesto integrado separado.

### V06 — Qualidade

**INFRASTRUCTURE — Infraestrutura (candidato):** Corrida check-in/liberação, rollback e chegada tardia; sem reocupação indevida. Fonte: [INF-DEM-FO-06-08](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
| Cenário | Oráculo |
|---|---|
| TST-FO-06-005 | Negado sem alteração/vazamento |
| TST-FO-06-017 | Intenção distinta; estado único |
| TST-FO-06-019 | Negar sem vazamento |
| TST-FO-06-020 | Motivo e histórico; denominadores corretos |
| TST-FO-06-024 | Antes não; no limite só elegível |
| TST-FO-06-025 | Um efeito compatível; sem reocupação |
| TST-FO-06-031 | Mesma chave; nenhuma duplicação |
| TST-FO-06-032 | Nova opção sem sobreposição |
| TST-FO-06-035 | Só commits; não dupla contagem |
| TST-FO-06-036 | Teclado, estados e UNKNOWN legíveis |

Todos não executados. Perfis, requisitos e tasks no registro de testes. Cobertura documental não prova conformidade.

### V07 — Operação

**INFRASTRUCTURE — Infraestrutura (candidato):** Monitorar conflitos e correções; preservar histórico e reconciliar. Fonte: [INF-DEM-FO-06-08](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Sinais de diagnóstico: Conflito de revisão, tentativa duplicada, não classificados e correções. Versão, digest, migração, perfil, evidência e responsável a preencher no As-Built. Correção exige análise de consumidores, regressão, publicação e composição homologada. Sem rollback destrutivo presumido.

## MOD-FO-06-09 — waitlist
<!-- DESIGN: mode=editorial; source=BLOCK-SHELL-v0.5.json; intent=encaixe no host, contexto e portas; focus=MOD-FO-06-09 -->
Integração com o host: consultar [Block Shell](INTEGRACAO-BLOCK-SHELL-v0.5.md) e a entrada MOD-FO-06-09 em BLOCK-SHELL-v0.5.json.

<!-- DESIGN: mode=editorial; source=COMPOSICAO-INTERNA-v0.5.json; intent=árvore de UI e biblioteca por módulo; focus=MOD-FO-06-09 -->
<!-- DESIGN: id=FIG-FO06-M09; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=contexto focal, comportamento, arquitetura e UI; output=svg; asset=assets/svg/modules/mod-09-comportamento.svg; context=assets/svg/modules/mod-09-contexto.svg -->

### V01 — Negócio

**INFRASTRUCTURE — Infraestrutura (candidato):** Oferta sem ocupação; aceite único dentro da janela. Fonte: [INF-DEM-FO-06-09](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Responsabilidade: Fila e otimização de horários. Atores: Gestor/operador/consumidor/worker autorizado. Limite: Desativado por padrão; não criar overbooking; sem aviso confiável não liberar automaticamente.

Requisitos: RF-FO-06-017, RF-FO-06-018, RF-FO-06-019, RF-FO-06-020, RF-FO-06-021, RF-FO-06-022, RF-FO-06-023.

### V02 — Arquitetura

**INFRASTRUCTURE — Infraestrutura (candidato):** Executar via composição confiável do Core Host; UI quando aplicável no Workspace. Portas e autoridade conforme Block Shell; topologia física não fixada. Fonte: [INF-DEM-FO-06-09](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Autoridade de dados: Fila, interesse, oferta e elegibilidade; Booking permanece autoridade da reserva.
Provedores lógicos: Resource, Availability, Policy, Booking, Attendance, Confirmation, Reminder. Consumidores: Agenda, indicadores, comunicação por FO-01. Relações via contrato/porta; não equivalem a imports nem acesso direto a tabelas.

```mermaid
flowchart LR
  P["Resource, Availability, Policy, Booking, Attendance, Confirmation, Reminder"] --> M["waitlist"]
  M --> C["Agenda, indicadores, comunicação por FO-01"]
```

### V03 — Engenharia

**INFRASTRUCTURE — Infraestrutura (candidato):** Persistência de interesse e oferta, UoW com Booking, clock, jobs, eventos e canal condicional. Fonte: [INF-DEM-FO-06-09](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Invariante: Oferta não ocupa horário; revalidar prazo, janela e autoridade; aceite cria Booking e atualiza fila atomicamente.

| Pacote candidato | Tipo | Estado |
|---|---|---|
| @syndes/fo06-waitlist-server | server | não publicado |
| @syndes/fo06-waitlist-ui | ui | não publicado |

| ID candidato | Símbolo | Pacote |
|---|---|---|
| UI-FO-06-09-01 | WaitlistPanel | @syndes/fo06-waitlist-ui |
| UI-FO-06-09-02 | SlotOfferDialog | @syndes/fo06-waitlist-ui |
| UI-FO-06-09-03 | SlotEligibilityBadge | @syndes/fo06-waitlist-ui |
| UI-FO-06-09-04 | ReleaseSlotDialog | @syndes/fo06-waitlist-ui |
| CMP-FO-06-09-01 | ReleaseEligibleSlotUseCase | @syndes/fo06-waitlist-server |
| CMP-FO-06-09-02 | ManageWaitlistUseCase | @syndes/fo06-waitlist-server |
| CMP-FO-06-09-03 | CandidateMatcher | @syndes/fo06-waitlist-server |
| CMP-FO-06-09-04 | IssueSlotOfferUseCase | @syndes/fo06-waitlist-server |
| CMP-FO-06-09-05 | RespondSlotOfferUseCase | @syndes/fo06-waitlist-server |
| CMP-FO-06-09-06 | WaitlistRepositoryPort | @syndes/fo06-waitlist-server |
| CMP-FO-06-09-07 | SlotOfferRepositoryPort | @syndes/fo06-waitlist-server |
| UI-FO-06-09-05 | RecoveredOccupancySummary | @syndes/fo06-waitlist-ui |

Paths, exports, assinaturas candidatas e migrações por meta estão em IMPLEMENTACAO-PACOTES, DETALHAMENTO-COMPONENTES e CONTRATOS-DADOS-MIGRACOES; validar semântica antes de implementar. Não inventar classe real a partir de candidato. SDK e contratos de bloco compartilháveis.

### V04 — Design

**INFRASTRUCTURE — Infraestrutura (candidato):** Representar módulo, host, capacidades, fronteiras de confiança e fluxos por porta; nenhuma seta implica serviço independente. Fonte: [INF-DEM-FO-06-09](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 

Especificação de controles, ocorrências de view, eventos, estados e ligação ao processamento: [Views e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md).
WaitlistPanel, SlotOfferDialog, SlotEligibilityBadge, ReleaseSlotDialog.
- WaitlistPanel: VIEW-FO-06-009; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- SlotOfferDialog: VIEW-FO-06-009; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- SlotEligibilityBadge: VIEW-FO-06-002, VIEW-FO-06-004, VIEW-FO-06-009; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.
- ReleaseSlotDialog: VIEW-FO-06-004, VIEW-FO-06-009; estados normal, loading, erro e demais aplicáveis; autoridade revalidada no backend.

- RecoveredOccupancySummary: VIEW-FO-06-001, VIEW-FO-06-010; Exibir encaixes efetivos e tempo recuperado sem dupla contagem.

### V05 — Gerenciamento

**INFRASTRUCTURE — Infraestrutura (candidato):** Vincular às metas, tarefas e gates existentes após análise de impacto; não provisionar antes de aceite; binding e limites pendentes. Fonte: [INF-DEM-FO-06-09](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Grupos EAP: 1.1.1, 1.1.2, 1.1.3, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.6.1, 1.6.2, 1.6.3, 1.6.4, 1.7.1, 1.7.2, 1.7.3, 1.7.4. Tasks individuais e precedências em RASTREABILIDADE-TASKS e MATRIZ-METAS; não criar novas tasks por duplicação. Release por pacote após build/teste/aceite; manifesto integrado separado.

### V06 — Qualidade

**INFRASTRUCTURE — Infraestrutura (candidato):** Concorrência de aceites, expiração, revisão e perda de resposta; sem reserva falsa. Fonte: [INF-DEM-FO-06-09](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
| Cenário | Oráculo |
|---|---|
| TST-FO-06-005 | Negado sem alteração/vazamento |
| TST-FO-06-023 | Não liberar sem condições |
| TST-FO-06-024 | Antes não; no limite só elegível |
| TST-FO-06-025 | Um efeito compatível; sem reocupação |
| TST-FO-06-026 | Retirada/expiração; isolamento |
| TST-FO-06-027 | 15/20 cabem; 30 não; revalida |
| TST-FO-06-028 | Ordenação determinística |
| TST-FO-06-029 | No máximo uma reserva nova |
| TST-FO-06-030 | Rejeitar inválida; replay seguro |
| TST-FO-06-031 | Mesma chave; nenhuma duplicação |
| TST-FO-06-032 | Nova opção sem sobreposição |
| TST-FO-06-033 | Suprimir obsoleto, sem resposta falsa |
| TST-FO-06-034 | Negar na ação; fake não produtivo |
| TST-FO-06-035 | Só commits; não dupla contagem |
| TST-FO-06-036 | Teclado, estados e UNKNOWN legíveis |

Todos não executados. Perfis, requisitos e tasks no registro de testes. Cobertura documental não prova conformidade.

### V07 — Operação

**INFRASTRUCTURE — Infraestrutura (candidato):** Backlog de ofertas, expiração, conflitos e retomada; suprimir vencidos. Fonte: [INF-DEM-FO-06-09](DEMANDAS-INFRA-FO-06-v0.5.json); o registro e as portas prevalecem sobre esta projeção. 
Sinais de diagnóstico: Ofertas expiradas, conflitos, tempo recuperado sem dupla contagem; falha de worker. Versão, digest, migração, perfil, evidência e responsável a preencher no As-Built. Correção exige análise de consumidores, regressão, publicação e composição homologada. Sem rollback destrutivo presumido.

## Composição transversal do FO-06
SchedulingScopeFilters e SchedulingProjectionPanel são de propriedade do pacote @syndes/fo06-ui, não de um módulo de domínio. Referências e consumidores em DESIGN-REGIOES. Contratos e SDK compartilhados permanecem em pacotes próprios. A lista de classes históricas foi alocada em DETALHAMENTO-COMPONENTES; não duplicar símbolos ou tornar CMP uma classe monolítica. Release de pacote não equivale a implantação. Consultar RELEASES-COMPATIBILIDADE.
