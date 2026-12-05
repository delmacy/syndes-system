# FO-06 — Revisão de componentização transversal v0.5
04/12/2026 | Complemento aos sete volumes da edição integrada v0.4 e B01–B12. Aplica [V00-STD-003](../../standard/V00-STD-003.md). Preserva nove módulos, 23 RF, 36 TST, 29 pacotes EAP, 98 tasks, metas, G00–G07 e recorte multiprofissional. G00 pendente. Não declara código, testes ou releases executados. Nomes de pacotes, componentes e alocações abaixo são candidatos; reconciliar em F00.

## 01 — Negócio e Produto
<!-- DESIGN: id=FIG-FO06-OV-01; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=figura contextual e leitura integrada; output=svg; asset=assets/svg/overview/fig-fo06-ov-01-jornada.svg -->
| ID | Módulo | Capacidade e limite |
|---|---|---|
| MOD-FO-06-01 | Resource | Recursos exclusivos, profissionais e serviços habilitados; não duplica pessoas/IAM. |
| MOD-FO-06-02 | Availability | Consulta de disponibilidade, regras e bloqueios; consulta não garante ocupação. |
| MOD-FO-06-03 | Booking | Reserva, cancelamento, reagendamento e histórico; autoridade única da ocupação. |
| MOD-FO-06-04 | Policy | Avaliação de regras vigentes e elegibilidade; não grava reserva. |
| MOD-FO-06-05 | Configuration | Rascunho e publicação autorizada de configuração, revisão e precedência. |
| MOD-FO-06-06 | Reminder | Planejamento, disparo e reconciliação de comunicação; canal FO-01. |
| MOD-FO-06-07 | Confirmation | Intenção de comparecer, validade e revisão; não equivale a presença. |
| MOD-FO-06-08 | Attendance | Check-in, classificação e correção auditada; não reocupa horário liberado. |
| MOD-FO-06-09 | Waitlist & Slot Optimization | Interesse, janela residual, oferta e encaixe; não grava Booking diretamente. |
Visão integrada: recurso e política permitem consultar disponibilidade; reserva transacional; lembretes, confirmação e comparecimento; eventual liberação e oferta sem dupla ocupação. Indicadores conforme COMPLEMENTOS e revisões v0.3/0.4; sem novas regras ou requisitos. Fichas de atores, regras, RF, indicadores e limites devem referenciar os registros canônicos, não replicar o texto.

## 02 — Arquitetura

Integração com Core Host: [Block Shell e contextos](INTEGRACAO-BLOCK-SHELL-v0.5.md). A autoridade permanece no host e nos módulos; cápsula lógica, não novo IAM ou container.

<!-- DESIGN: id=FIG-FO06-OV-02; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=figura contextual e leitura integrada; output=svg; asset=assets/svg/overview/fig-fo06-ov-02-modulos.svg -->
Dependências funcionais (não são imports obrigatórios): 02 usa 01/04; 03 usa 02/04; 05 publica configuração para 01/02 e política conforme contrato; 06 agenda e usa FO-01; 07 consulta 03; 08 coordena 03 conforme revisão; 09 solicita 03/08 e consulta janela/elegibilidade; 06 agenda avaliações/ofertas. Composição de liberação 03/08 e aceite 09/03 exige UoW compatível. Não resolver relação circular via import mútuo: contratos/portas e orquestração no host, eventos para efeitos assíncronos. Mapear dependências concretas antes de build. Provedores FO-02/05, FO-01, IAM/CORE e consumidores FO-03/04/10 conforme B06/B08 v0.4. Agendas por recurso, projeção consolidada, sem duplicação.
```mermaid
flowchart TD
  R[01 Resource] --> A[02 Availability]
  P[04 Policy] --> A
  A --> B[03 Booking: autoridade da ocupação]
  P --> B
  C[05 Configuration] --> R
  C --> P
  B --> K[07 Confirmation]
  B --> T[08 Attendance]
  B --> M[06 Reminder]
  K --> O[Composição autorizada]
  T --> O
  B --> O
  W[09 Waitlist] --> O
  O --> U[UoW / portas / outbox]
```
Setas indicam colaboração conceitual, não grafo de imports. Manter diagramas de contexto e fronteiras por módulo, com autoridade de dados, portas e falhas; confirmar a direção concreta com contratos. Nenhum novo serviço/container obrigatório.

## 03 — Engenharia e implementação técnica (IMP)
<!-- DESIGN: id=FIG-FO06-OV-03; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=figura contextual e leitura integrada; output=svg; asset=assets/svg/overview/fig-fo06-ov-03-camadas.svg -->
Preservar B09 lógico, B08 contratos e B11 físico. Stack candidata NestJS/Next.js/PostgreSQL e ferramentas existentes, sem migração automática. Inventário de pacotes em MODULAR-REGISTRY-v0.5.json; nomes com namespace candidato. Cada servidor contém domínio, aplicação, portas, adaptadores, exports, migrações aplicáveis e testes. UI não importa servidor. SDK e contratos inicialmente compartilháveis no bloco; separar por módulo quando houver benefício de release/ownership. Host compõe por interfaces; não instalar pacote por tenant. Não duplicar classes já identificadas: reconciliar CLS com símbolos e paths reais.
| IMP | Especificação a manter |
|---|---|
| 01 | ADR de tecnologia e integração com monorepo existente |
| 02 | Estrutura, paths e exports públicos |
| 03–04 | Inventário de módulos/pacotes com proprietário e estado |
| 05–06 | Componentes de servidor/UI, símbolos, responsabilidades e consumidores |
| 07 | DTOs, schemas, eventos, SDK, portas, compatibilidade |
| 08–09 | Arquivos e unidades de código relevantes, vínculo CLS e requisitos |
| 10 | Tabelas, autoridade, constraints, migrations e UoW |
| 11 | Grafo de imports/dependências e fronteiras proibidas |
| 12–13 | Build, artefatos, testes, SemVer, registry e publicação |
| 14–15 | Manifesto de composição e rastreabilidade RF/CTR/CLS/VIEW/TST/TASK |
Cada ficha modular contém ID, responsabilidade, referências, pacote, componentes, dependências, autoridade, implementação prevista/real, testes, release e lacunas. Sem versão publicada presumida.

## 04 — Design modular e composição
<!-- DESIGN: id=FIG-FO06-OV-04; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=figura contextual e leitura integrada; output=svg; asset=assets/svg/overview/fig-fo06-ov-04-vistas.svg -->
Design system global: tokens semânticos e elementos genéricos; design do módulo: componentes de domínio; composição: tela reúne componentes com propriedade preservada. Inventário candidato no registro. Policy e Reminder sem UI direta inicial; configuração/projeção exibida por outros módulos. Não confundir proprietário de UI com autoridade de dados. Cada vista exige desenho de usuário e mapa técnico de regiões, estados e ações. As dez VIEW existentes e seus tasks permanecem em COMPLEMENTOS; matriz candidata de composição no registro.
Exemplo VIEW-FO-06-002, mapa de propriedade (wireframe de engenharia):
```text
+---------------------------------------------------+
| Shell global / contexto                           |
+---------------------------------------------------+
| Resource: seletor profissional                    |
+--------------------------------+------------------+
| Booking: agenda                | Confirmation:    |
| Availability: horários livres  | estado de intenção|
| Booking: cartões de reserva    | Attendance:      |
|                                | estado de chegada |
+--------------------------------+------------------+
| Booking: nova reserva / reagendar                 |
+---------------------------------------------------+
```
A agenda consolidada exibe colunas por recurso na visão diária; mesma reserva não duplica. Cada elemento tem owner, consumidores, estado normal/vazio/loading/erro/conflito/UNKNOWN/sem permissão quando aplicável, ação e contrato. Backend revalida. Mockups das dez vistas ainda precisam reconciliação e fontes versionadas; este mapa não é design homologado.

## 05 — Gerenciamento
<!-- DESIGN: id=FIG-FO06-OV-05; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=figura contextual e leitura integrada; output=svg; asset=assets/svg/overview/fig-fo06-ov-05-metas-gates.svg -->
Preservar EAP/tasks v0.2 e planejamento por metas; vincular cada tarefa a módulos, pacotes e entregáveis existentes (muitos-para-muitos). Não renumerar ou criar trabalho duplicado; se surgir esforço adicional, registrar mudança formal. Referências iniciais das VIEW e tasks no COMPLEMENTOS; cobertura integral das 98 tasks pendente de importação/reconciliação. F00: validar inventários, contratos, ferramentas, ownership e lacunas; gates G00–G07 mantidos. Acompanhar por dimensão: especificado, implementado, integrado, testado, publicado, homologado e implantado, sem converter checklist em progresso fictício.

## 06 — Qualidade
<!-- DESIGN: id=FIG-FO06-OV-06; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=figura contextual e leitura integrada; output=svg; asset=assets/svg/overview/fig-fo06-ov-06-qualidade.svg -->
Por módulo: Resource valida escopo/serviço; Availability janela/bloqueio; Booking concorrência/idempotência/UNKNOWN; Policy regras/limites; Configuration revisão/autoridade; Reminder atraso/duplicação; Confirmation revisão e intenção; Attendance check-in/ausência/correção; Waitlist elegibilidade/oferta/aceite concorrente. Esses são temas de cobertura, não novos TST numerados. Mapear os 36 TST existentes, incluir testes de exports, imports proibidos, contratos e regressão visual onde aplicável. L0–L5 e G03 PostgreSQL preservados. Testes de mocks não provam SQL, autorização real ou entrega. PASS só por evidência de execução. Mudanças em contrato/UI compartilhada exigem regressão de consumidores; CI calcula impacto.

## 07 — Operação e sustentação
<!-- DESIGN: id=FIG-FO06-OV-07; mode=editorial; source=DIRECAO-DE-ARTE-FO-06-v0.5.md; intent=figura contextual e leitura integrada; output=svg; asset=assets/svg/overview/fig-fo06-ov-07-release.svg -->
Manifesto de composição registra versões exatas de pacotes, commit, lockfile, artefato/digest, migrações, perfil, evidências, gate e compatibilidade. Publicação de pacote não significa deploy. G06 laboratório isolado, G07 integração real; nenhuma produção com fakes. Incidentes relacionam módulo/pacote/componente/versão/contrato/testes. Reconciliar UNKNOWN pela mesma chave; logs sem dados pessoais. Rollback compatível com schema, backup/restore e runbook aprovado antes de produção. As-Designed e As-Built distintos conforme CFG-SYNDES-001.

## Critério de fechamento documental
Fonte canônica única: main. README existente reconhece falta de importação integral do texto-base v0.2, EAP e fontes gráficas. A revisão v0.5 é complemento, não consolidação integral. Importar e reconciliar fontes ausentes, validar IDs e vínculos de 23 RF/36 TST/98 tasks, produzir mapas das dez vistas e fichas completas, então gerar PDF integrado a partir do commit. Não ocultar lacunas nem declarar G00 aprovado. Não há limite de páginas.

## Complemento transversal INF — v0.5-INF.1

As sete áreas acima passam a considerar FRONTEND, BACKEND, DATA, INFRASTRUCTURE e os eixos INTEGRATION e CROSS-CUTTING conforme V00-STD-003 seção 9. A [matriz de demanda por módulo](DEMANDAS-INFRA-FO-06-v0.5.json) complementa o Block Shell, sem criar portas de negócio redundantes. A [infraestrutura global](../../global/infrastructure/README.md) consolida capacidades e candidatos de provimento, com separação de topologia lógica e física. A revisão não fixa hosts, não aprova SLO, não altera gates, módulos, requisitos ou contagens. O desenho geral de camadas e a geração editorial precisam incorporar INF antes de nova edição consolidada.
