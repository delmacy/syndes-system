# business — Fichas reutilizáveis (v0.1)

Cada ficha é uma instância do schema correspondente; campos vazios não constituem especificação. Use QST para valores não decididos e justifique não aplicabilidade. Campos comuns: id estável, title, status, source, refs, openQuestions, kind.

## NEC — Necessidade (B01)

Cada capacidade tem uma necessidade e resultado observável.

| Campo | Conteúdo a elicitar |
|---|---|
| `actorRefs` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `problem` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `outcome` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `measure` | [preencher conforme tipo e semântica em models/business.schema.json] |

## ACT — Ator (B01)

Identificar limites de responsabilidade; ator não é automaticamente papel IAM.

| Campo | Conteúdo a elicitar |
|---|---|
| `nature` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `responsibility` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `objective` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `context` | [preencher conforme tipo e semântica em models/business.schema.json] |

## CAP — Capacidade (B01)

Capacidade independente de UI; não equivale a módulo.

| Campo | Conteúdo a elicitar |
|---|---|
| `needRefs` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `owner` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `inputs` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `outcomes` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `consumers` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `exclusions` | [preencher conforme tipo e semântica em models/business.schema.json] |

## SCOPE — Contexto e fronteiras (B01)

Responsabilidades e exclusões explícitas.

| Campo | Conteúdo a elicitar |
|---|---|
| `included` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `excluded` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `delegated` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `context` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `owners` | [preencher conforme tipo e semântica em models/business.schema.json] |

## VAR — Variante e contexto (B01)

Variações não enfraquecem invariantes globais.

| Campo | Conteúdo a elicitar |
|---|---|
| `condition` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `baseRef` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `changes` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `invariants` | [preencher conforme tipo e semântica em models/business.schema.json] |

## QST — Questão, premissa, risco ou dispensa (B01/B12)

Pendência não equivale a aprovado; dispensa requer justificativa e autoridade.

| Campo | Conteúdo a elicitar |
|---|---|
| `category` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `statement` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `impact` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `blocking` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `owner` | [preencher conforme tipo e semântica em models/business.schema.json] |
| `resolution` | [preencher conforme tipo e semântica em models/business.schema.json] |
