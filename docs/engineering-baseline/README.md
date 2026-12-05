# Syndes — Baseline de Engenharia

**Data de referência:** 2026-11-30  
**Estado:** consolidação documental em revisão.

## Finalidade

Preservar as decisões da nova etapa de engenharia, separadamente da documentação anterior. Esta pasta não substitui automaticamente os documentos existentes, não altera o código e não comprova implementação. Divergências entre versões devem ser explicitamente reconciliadas.

## Decisões consolidadas

| ID | Decisão | Estado |
|---|---|---|
| EB-001 | O bloco de solução é a unidade de gestão de engenharia; jornadas são unidades de especificação comportamental e módulos são unidades de organização técnica. | Diretriz acordada |
| EB-002 | Preservar o catálogo de 107 blocos horizontais em 9 setores, os 30 volumes globais e os 12 volumes temáticos por bloco. | Diretriz acordada |
| EB-003 | Preservar Stage Assembly v0.6: montagem de etapas confirmadas, script da etapa e histórico técnico separado. | Formato aprovado |
| EB-004 | Escolhas provisórias não constituem etapas confirmadas. Retorno visual não desfaz efeitos persistidos; compensações exigem operações explícitas. | Diretriz acordada |
| EB-005 | Separar arquitetura lógica, arquitetura de implantação, contratos, modelos de dados e especificações comportamentais. | Diretriz acordada |
| EB-006 | Desenvolvimento no PC, versionamento GitHub, CI/CD por GitHub Actions, execução em hospedagem gerenciada. Staging separado de produção; promover o mesmo artefato homologado quando suportado. | Diretriz acordada; provedor pendente |
| EB-007 | Especificar necessidades, capacidades, fronteiras, regras, estados, invariantes, autoridade, propriedade dos dados, degradação e alocação de requisitos. | Diretriz de elicitação |
| EB-008 | Acompanhar completude documental, implementação, conformidade e integração como dimensões independentes. | Diretriz de gestão |
| EB-009 | V00-STD-001 v0.1: padrão mestre proposto com 72 critérios distribuídos em 12 volumes, a validar com FO-06 antes da aprovação 1.0. | Proposta |
| EB-010 | Fontes textuais e estruturadas versionadas em Markdown/JSON/YAML; visualizações HTML/SVG e protótipos como representações complementares. | Diretriz acordada |

## Volumes por bloco

- B01 — Negócio, escopo e capacidades
- B02 — Processos, regras e estados
- B03 — Requisitos funcionais
- B04 — Requisitos não funcionais
- B05 — Jornadas, decisões e exceções
- B06 — Arquitetura lógica
- B07 — Informação e dados
- B08 — Contratos e integrações
- B09 — Módulos, componentes e classes
- B10 — Aplicações e configurações
- B11 — Implementação física e implantação
- B12 — Composição, aceite e rastreabilidade

## Regras de manutenção

1. Registrar novas decisões com identificador estável, data, contexto, decisão, justificativa, impactos, estado e referências.
2. Distinguir proposta, aprovação, substituição e comprovação por evidências.
3. Preservar decisões anteriores e indicar explicitamente a decisão que as substitui.
4. Não tratar protótipos simulados como execução real nem inventários conceituais como módulos implementados.
5. Não armazenar credenciais, dados pessoais de clientes ou segredos de infraestrutura neste repositório público.
6. Confrontar alterações de código com a versão pertinente da especificação, sem confundir planejamento com engenharia de requisitos.

## Organização prevista

- `standard/`: padrão mestre, critérios, schemas e modelos reutilizáveis.
- `decisions/`: registros individuais de decisão.
- `global/`: catálogo e arquitetura geral.
- `deployment/`: arquitetura de implantação e tecnologias.
- `blocks/`: especificações e modelos por bloco de solução.
- `prototypes/`: representações interativas e demonstrações identificadas como simulações.

As subpastas serão materializadas à medida que receberem arquivos. Este README é o registro inicial, não a importação integral dos artefatos produzidos nas conversas.

## Melhorias futuras registradas

- [EVOL-DWF-001 — Syndes Digital Workforce (Força de Trabalho Digital)](global/management/EVOLUCAO-FORCA-DE-TRABALHO-DIGITAL-v0.1.md): gestão e orquestração central de agentes pela Syndes, sustentação e melhoria supervisionadas, assistentes especializados para clientes. Concepção candidata, sem alteração do catálogo de 107 blocos ou autorização de construção.

## Governança e componentização transversal — 04/12/2026

- [V00-STD-003](standard/V00-STD-003.md): fonte canônica exclusiva no repositório, componentização transversal, ownership, pacotes e releases independentes; PDF derivado de revisão Git. Diretriz aplicável aos 107 blocos; FO-06 é piloto.
- [FO-06 v0.5 — revisão transversal](blocks/FO-06/COMPONENTIZACAO-TRANSVERSAL-FO-06-v0.5.md) e [registro modular candidato](blocks/FO-06/MODULAR-REGISTRY-v0.5.json). Lacunas históricas explicitadas; não substituir as fontes anteriores nem declarar G00 aprovado.

## Infraestrutura e dimensões técnicas — 04/12/2026

- [Syndes Infrastructure](global/infrastructure/README.md): vista global de capacidades, provimento, perfis e continuidade; distinta de manifests reais e arquitetura de deployment.
- [V00-STD-003, seção 9](standard/V00-STD-003.md#9-dimensões-técnicas-e-infraestrutura--complemento-04122026): sete áreas e seis dimensões (FRONTEND, BACKEND, DATA, INFRASTRUCTURE, INTEGRATION, CROSS-CUTTING), com badges por extenso conforme padrão editorial.
- [Demandas INF do FO-06](blocks/FO-06/DEMANDAS-INFRA-FO-06-v0.5.json): piloto para os nove módulos, sem binding operacional comprovado.
