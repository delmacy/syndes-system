# ui — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## VIEW — Aplicação e navegação (B10)

Jornada como navegação principal; sem novas abas obrigatórias no Explorer.

| Campo | Conteúdo a elicitar |
|---|---|
| `actorRefs` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `context` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `entry` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `exit` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `elementRefs` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `stageRefs` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `permissionRefs` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `accessibility` | [preencher conforme tipo e semântica em models/ui.schema.json] |

## UI — Componente e interação (B10)

Eventos visuais não criam etapa confirmada; acessibilidade inclui teclado, foco e feedback.

| Campo | Conteúdo a elicitar |
|---|---|
| `viewRef` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `role` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `label` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `states` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `events` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `validation` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `accessibility` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `designTokenRefs` | [preencher conforme tipo e semântica em models/ui.schema.json] |

## WIZ — Wizard e configuração (B10)

Validar antes de publicar; nenhuma publicação parcial não especificada.

| Campo | Conteúdo a elicitar |
|---|---|
| `actorRef` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `steps` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `configSchema` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `draft` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `versionCheck` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `publish` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `rollback` | [preencher conforme tipo e semântica em models/ui.schema.json] |

## DESIGN — Design system e acessibilidade (B10)

Tokens e componentes compartilhados; verificação contextual de contraste, foco, nome e estado.

| Campo | Conteúdo a elicitar |
|---|---|
| `token` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `value` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `usage` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `states` | [preencher conforme tipo e semântica em models/ui.schema.json] |
| `accessibilityCriteria` | [preencher conforme tipo e semântica em models/ui.schema.json] |
