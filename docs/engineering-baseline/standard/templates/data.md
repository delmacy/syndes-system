# data — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## ENT — Entidade e dicionário (B07)

Fonte de verdade, cardinalidades, qualidade e temporalidade explícitas.

| Campo | Conteúdo a elicitar |
|---|---|
| `owner` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `identity` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `attributes` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `relations` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `authority` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `lifecycle` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `retention` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `invariantRefs` | [preencher conforme tipo e semântica em models/data.schema.json] |

## DATAFLOW — Propriedade, linhagem e CRUD (B07)

CRUD é por operação e não concede acesso; regras de privacidade aplicáveis.

| Campo | Conteúdo a elicitar |
|---|---|
| `entityRef` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `sourceOfTruth` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `operationRef` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `access` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `purpose` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `classification` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `retention` | [preencher conforme tipo e semântica em models/data.schema.json] |

## EXEC — Persistência de execução (B07/B11)

Não impor event sourcing ou engine universal; justificar categorias não aplicáveis.

| Campo | Conteúdo a elicitar |
|---|---|
| `journeyRef` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `definition` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `instance` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `draft` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `operation` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `businessEntity` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `history` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `projection` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `versionPolicy` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `recovery` | [preencher conforme tipo e semântica em models/data.schema.json] |
| `retention` | [preencher conforme tipo e semântica em models/data.schema.json] |
