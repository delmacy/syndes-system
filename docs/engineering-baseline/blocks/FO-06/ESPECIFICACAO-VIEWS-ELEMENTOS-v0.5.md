# FO-06 — Especificação de vistas e elementos

Estado As-Designed candidato. A fonte estruturada ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json identifica 101 elementos reutilizáveis e 153 ocorrências em 10 vistas. Cada ocorrência referencia um elemento do componente. Repetição dinâmica (linhas, cards) usa chave de dado própria, não novo ID documental. Wireframe expandido por região é complemento do mapa geométrico existente; não altera DESIGN-REGIOES. Modal Nova reserva é proposta de apresentação, não decisão de produto homologada.

## Separação de camadas
UI: pacote UI por módulo, componentes e primitivas de front-shared; eventos e estado visual. Recepção: cliente SDK, contratos e adapter/controller no Core Host; normalização, validação de schema, escopo e autorização. Processamento: pacote server, casos de uso, portas e domínio; autoridade sobre dados e transações. Output: DTO/erro/evento e projeção autorizada para UI. UI não importa server, não acessa banco, não autentica novamente no IAM. Policy/Reminder não têm UI própria; sua configuração e projeções são consumidas por componentes registrados. Block Shell fornece contexto confiável. Nenhuma nova aplicação ou microsserviço implícito.

## Identificadores
UI-FO-06-03-03/E01:BTN-CONFIRM é definição reutilizável; VIEW-FO-06-003/E009 (ver registro para número exato) identifica ocorrência. IDs não são HTML id global; em runtime incluir chave estável de instância. Tipos: FLD campo, BTN ação, MDL modal, MSG mensagem, STS estado, LST lista, GRD grade, CRD cartão, CNT container, LBL rótulo, MET métrica. LOCAL não produz efeito de domínio; NAV navegação; OUTPUT projeção; CTR contrato existente; PENDING contrato/binding não reconciliado. Flags de estado e origem independentes. Não gerar endpoint fictício ou declarar implementado.

## Views
### VIEW-FO-06-001:DASHBOARD
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-001; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-001-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: page. Página candidata; diálogos internos identificados como MDL. Regiões: 6. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

### VIEW-FO-06-002:AGENDA
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-002; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-002-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: page. Página candidata; diálogos internos identificados como MDL. Regiões: 4. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

### VIEW-FO-06-003:NOVA-RESERVA
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-003; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-003-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: modal. Modal proposto conforme solicitação de detalhamento; não homologado. Regiões: 4. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

### VIEW-FO-06-004:DETALHE-DA-RESERVA
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-004; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-004-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: page. Página candidata; diálogos internos identificados como MDL. Regiões: 6. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

### VIEW-FO-06-005:RECURSOS-E-DISPONIBILIDADE
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-005; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-005-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: page. Página candidata; diálogos internos identificados como MDL. Regiões: 3. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

### VIEW-FO-06-006:WIZARD
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-006; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-006-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: page. Página candidata; diálogos internos identificados como MDL. Regiões: 5. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

### VIEW-FO-06-007:PRE-CONFIRMACOES
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-007; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-007-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: page. Página candidata; diálogos internos identificados como MDL. Regiões: 2. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

### VIEW-FO-06-008:CHECK-IN
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-008; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-008-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: page. Página candidata; diálogos internos identificados como MDL. Regiões: 3. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

### VIEW-FO-06-009:FILA-E-ENCAIXE
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-009; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-009-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: page. Página candidata; diálogos internos identificados como MDL. Regiões: 4. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

### VIEW-FO-06-010:INDICADORES
<!-- DESIGN: id=FIG-DETAIL-VIEW-FO-06-010; mode=editorial; output=svg; asset=assets/svg/views/view-fo-06-010-elementos.svg; source=ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json -->
Apresentação: page. Página candidata; diálogos internos identificados como MDL. Regiões: 5. Consultar registro de elementos, bindings, eventos, regras, contratos, outputs/estados e testes.

## Estados e qualidade
- loading: impedir envio duplicado e manter dados conforme contexto
- empty: vazio legítimo distinto de falha
- invalid: erro associado ao campo, preservar rascunho
- forbidden: sem revelar recurso não autorizado
- conflict/stale: reconsultar e preservar intenção quando aplicável
- UNKNOWN: não anunciar sucesso, reconciliar pela mesma chave
- success: somente resultado confirmado; atualizar projeções
- keyboard: foco, rótulo e status textual; modal retorna foco ao acionador
Campos de estruturas compostas, tipos definitivos de DTO, validação de schema, ERD, DDL, adapters concretos e vinculação exata de slots continuam pendentes. Não usar o wireframe para inventar semântica ausente. Codex deve seguir o registro, reconciliar PENDING com contratos e testar casos negativos antes de implementar.

## Raiz e wireframe anotado
Cada view possui /ROOT (PAGE ou MDL), com tipo, nome e comportamento de fechamento. Os SVGs de elementos preservam regiões da grade 12×9, expandindo sua escala para acomodar códigos. Cada ocorrência E possui definição, tipo candidato de controle, direção, binding, evento, regra de habilitação, contratos e estados. A escolha de adaptador e schemas definitivos continua candidata. A raiz é composição, não novo módulo.

## Nova reserva — rastreabilidade de entrada e saída
E001 consumidor → customerId; E002 serviço → serviceId; E004 recurso → resourceId; E007 intervalo → startInstant; E009 confirmar → idempotencyKey por intenção e CTR-002. E010 fecha edição, não cancela reserva. E011 mostra resultado confirmado ou falha/UNKNOWN; após commit, atualizar projeções autorizadas. Os resultados lógicos dos 18 contratos são referenciados no registro de integração dos controles; tipos definitivos, schemas HTTP e contratos internos não estão homologados.
