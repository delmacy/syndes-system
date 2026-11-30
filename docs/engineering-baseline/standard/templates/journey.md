# journey — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## BPM — Processo e raias (B02)

Processo pode ter handoffs e ciclos; referências de passo locais.

| Campo | Conteúdo a elicitar |
|---|---|
| `trigger` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `actorRefs` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `steps` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `outcomes` | [preencher conforme tipo e semântica em models/journey.schema.json] |

## UC — Jornada e grafo (B05)

Definição imutável após publicação; ciclo permitido; fork/join explícito e política de espera.

| Campo | Conteúdo a elicitar |
|---|---|
| `version` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `entry` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `stages` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `terminals` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `actorRefs` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `capabilityRefs` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `precondition` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `postcondition` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `transitions` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `parallelism` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `joins` | [preencher conforme tipo e semântica em models/journey.schema.json] |

## SG — Etapa Stage Assembly (B05)

Draft substituível; efeito persistido só muda com operação autorizada; estado observado separado.

| Campo | Conteúdo a elicitar |
|---|---|
| `journeyRef` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `actorRef` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `action` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `inputs` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `validation` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `assembly` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `stateBefore` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `stateAfter` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `observed` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `operationRefs` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `decisionRefs` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `errorRefs` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `resume` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `testRefs` | [preencher conforme tipo e semântica em models/journey.schema.json] |

## COV — Cobertura comportamental (B05/B12)

Cobrir transições, fronteiras, ciclos relevantes e exceções, não enumerar combinações infinitas.

| Campo | Conteúdo a elicitar |
|---|---|
| `journeyRef` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `obligations` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `testRefs` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `excluded` | [preencher conforme tipo e semântica em models/journey.schema.json] |
| `method` | [preencher conforme tipo e semântica em models/journey.schema.json] |
