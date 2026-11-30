# requirements — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## RN — Regra de negócio (B02)

Definir exceções e precedência; não duplicar decisões.

| Campo | Conteúdo a elicitar |
|---|---|
| `condition` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `obligation` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `scope` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `precedence` | [preencher conforme tipo e semântica em models/requirements.schema.json] |

## INV — Invariante (B02/B07)

Proteger em todos os caminhos concorrentes.

| Campo | Conteúdo a elicitar |
|---|---|
| `predicate` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `scope` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `enforcement` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `violation` | [preencher conforme tipo e semântica em models/requirements.schema.json] |

## RF — Requisito funcional (B03)

Uma obrigação verificável; origem e alocação explícitas.

| Campo | Conteúdo a elicitar |
|---|---|
| `originRefs` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `trigger` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `precondition` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `behavior` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `postcondition` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `allocationRefs` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `acceptanceRefs` | [preencher conforme tipo e semântica em models/requirements.schema.json] |

## RNF — Requisito de qualidade (B04)

Medida e cenário verificável; valor pendente deve remeter a QST.

| Campo | Conteúdo a elicitar |
|---|---|
| `quality` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `stimulus` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `environment` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `response` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `measure` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `acceptanceRefs` | [preencher conforme tipo e semântica em models/requirements.schema.json] |

## AC — Critério de aceite (B03/B12)

Oráculo observável, sem confundir aceite com teste executado.

| Campo | Conteúdo a elicitar |
|---|---|
| `given` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `when` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `then` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `oracle` | [preencher conforme tipo e semântica em models/requirements.schema.json] |

## POL — Política temporal, qualidade ou configuração (B02/B04)

Explicitar vigência, zona, limites e versões quando aplicáveis.

| Campo | Conteúdo a elicitar |
|---|---|
| `scope` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `condition` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `rule` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `timezone` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
| `versioning` | [preencher conforme tipo e semântica em models/requirements.schema.json] |
