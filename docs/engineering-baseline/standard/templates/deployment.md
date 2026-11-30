# deployment — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## DEP — Stack, ambiente e topologia (B11)

Não expor valores secretos; versão e provedor não escolhidos são QST, não defaults.

| Campo | Conteúdo a elicitar |
|---|---|
| `environment` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `technology` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `version` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `unit` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `network` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `dependencies` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `configuration` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `secretsPolicy` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `artifact` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `rollback` | [preencher conforme tipo e semântica em models/deployment.schema.json] |

## PHY — Mapeamento físico de dados (B11)

Mapear ENT para armazenamento e distinguir proposta de migration aplicada.

| Campo | Conteúdo a elicitar |
|---|---|
| `entityRef` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `store` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `table` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `keys` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `constraints` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `indexes` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `migration` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `access` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `retention` | [preencher conforme tipo e semântica em models/deployment.schema.json] |

## OPS — Operação, observabilidade e continuidade (B11)

RPO/RTO e limites dependem de elicitação; logs não incluem dados sensíveis desnecessários.

| Campo | Conteúdo a elicitar |
|---|---|
| `scope` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `signals` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `correlation` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `alerts` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `backup` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `restore` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `recoveryObjectives` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `rollback` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
| `privacy` | [preencher conforme tipo e semântica em models/deployment.schema.json] |
