# operation — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## CTR — Contrato e evento (B08)

Semântica independe de HTTP; evento declara entrega e deduplicação; fonte executável vinculada quando existir.

| Campo | Conteúdo a elicitar |
|---|---|
| `version` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `provider` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `consumers` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `transport` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `semantics` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `input` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `output` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `authorityRefs` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `errorRefs` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `compatibility` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `delivery` | [preencher conforme tipo e semântica em models/operation.schema.json] |

## OP — Operação e fronteira transacional (B09/B11)

Operação externa não integra automaticamente transação local; especificar garantia e evidência.

| Campo | Conteúdo a elicitar |
|---|---|
| `contractRef` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `owner` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `reads` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `writes` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `atomicBoundary` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `concurrency` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `idempotency` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `authorization` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `externalEffects` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `commitEvidence` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `rollback` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `reconciliation` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `errorRefs` | [preencher conforme tipo e semântica em models/operation.schema.json] |

## EC — Falha e recuperação (B05/B08/B11)

UNKNOWN não é rollback; não emitir novo comando enquanto efeito original não for reconciliado.

| Campo | Conteúdo a elicitar |
|---|---|
| `operationRef` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `category` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `cause` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `priorState` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `actualState` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `observedState` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `contractError` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `actorMessage` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `recovery` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `retry` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `compensation` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `evidence` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `testRefs` | [preencher conforme tipo e semântica em models/operation.schema.json] |

## DEPENDS — Dependência e compatibilidade (B06/B08)

Contrato pertence ao provedor; ausência tem comportamento definido.

| Campo | Conteúdo a elicitar |
|---|---|
| `provider` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `consumer` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `contractRefs` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `strength` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `absence` | [preencher conforme tipo e semântica em models/operation.schema.json] |
| `compatibility` | [preencher conforme tipo e semântica em models/operation.schema.json] |
