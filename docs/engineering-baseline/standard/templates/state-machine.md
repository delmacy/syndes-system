# state-machine — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## SM — Ciclo de vida de entidade (B02)

Estados de negócio distintos de UI/execução; terminais não têm saída; reabertura exige estado não terminal e transição autorizada.

| Campo | Conteúdo a elicitar |
|---|---|
| `entityRef` | [preencher conforme tipo e semântica em models/state-machine.schema.json] |
| `initial` | [preencher conforme tipo e semântica em models/state-machine.schema.json] |
| `states` | [preencher conforme tipo e semântica em models/state-machine.schema.json] |
| `transitions` | [preencher conforme tipo e semântica em models/state-machine.schema.json] |
| `invariantRefs` | [preencher conforme tipo e semântica em models/state-machine.schema.json] |
