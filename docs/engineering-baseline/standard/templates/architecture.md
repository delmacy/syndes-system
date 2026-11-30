# architecture — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## ARC — Contexto, domínios e componentes (B06)

Diagrama derivado das fronteiras; dependências têm dono e direção.

| Campo | Conteúdo a elicitar |
|---|---|
| `scope` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `boundaries` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `nodes` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `edges` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `constraints` | [preencher conforme tipo e semântica em models/architecture.schema.json] |

## SEQ — Sequência e handoff (B06/B08)

Mensagens e efeitos em ordem; distinguir chamadas e eventos assíncronos.

| Campo | Conteúdo a elicitar |
|---|---|
| `operationRef` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `participants` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `steps` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `transaction` | [preencher conforme tipo e semântica em models/architecture.schema.json] |

## MODE — Modo de operação (B06)

Modo degradado não contorna regras ou autorização.

| Campo | Conteúdo a elicitar |
|---|---|
| `mode` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `entryCondition` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `allowed` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `blocked` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `exitCondition` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `owner` | [preencher conforme tipo e semântica em models/architecture.schema.json] |

## ADR — Decisão arquitetural (B06/B12)

Registrar proposta, aprovação e substituição sem apagar histórico.

| Campo | Conteúdo a elicitar |
|---|---|
| `context` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `alternatives` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `decision` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `rationale` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `consequences` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
| `supersedes` | [preencher conforme tipo e semântica em models/architecture.schema.json] |
