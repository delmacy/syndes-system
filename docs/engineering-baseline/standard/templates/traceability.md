# traceability — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## TST — Especificação de teste (B12)

Teste especificado não é teste executado; evidência vinculada a SHA.

| Campo | Conteúdo a elicitar |
|---|---|
| `obligationRefs` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `given` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `when` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `then` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `oracle` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `environment` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `method` | [preencher conforme tipo e semântica em models/traceability.schema.json] |

## LINK — Relação tipada (B12)

Relações muitos-para-muitos; direção explícita e IDs resolvíveis.

| Campo | Conteúdo a elicitar |
|---|---|
| `from` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `to` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `relation` | [preencher conforme tipo e semântica em models/traceability.schema.json] |

## CMPOS — Composição e integração (B12)

Integração tem condição e critério próprio; não inferir de build verde.

| Campo | Conteúdo a elicitar |
|---|---|
| `capabilityRefs` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `componentRefs` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `contractRefs` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `preconditions` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `acceptanceRefs` | [preencher conforme tipo e semântica em models/traceability.schema.json] |

## CONF — Confronto com implementação (B12)

Não declarar conformidade sem prova e revisão da baseline.

| Campo | Conteúdo a elicitar |
|---|---|
| `baseline` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `commit` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `requirementRefs` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `verdict` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `evidence` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `exception` | [preencher conforme tipo e semântica em models/traceability.schema.json] |

## MAP — Correspondência legado/nova baseline (B12)

Legado congelado preservado; substituição exige decisão explícita.

| Campo | Conteúdo a elicitar |
|---|---|
| `legacyPath` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `legacyId` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `newRefs` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `disposition` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
| `rationale` | [preencher conforme tipo e semântica em models/traceability.schema.json] |
