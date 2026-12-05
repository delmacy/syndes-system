# FO-06 — Central de Agendamento

**Baseline histórica v0.4.0 (30/11/2026); revisão documental v0.5 em proposta.** Escopo autorizado; detalhamento e homologação pendentes.

## Ordem de leitura e precedência

- [Revisão v0.4](Syndes_FO-06_Revisao_Encaixes_Testes_v0.4.md): encaixes condicionais, fila de interessados, contexto arquitetural e laboratório isolado.
- [Revisão v0.3](Syndes_FO-06_Revisao_Confirmacao_Checkin_v0.3.md): confirmação antecipada, check-in e comparecimento.
- [Exemplo parcial da biblioteca](../../standard/examples/FO-06.json): exemplo de formalização anterior, não baseline completa; aplicar precedência das revisões.

As revisões complementam a especificação-base v0.2 produzida na conversa. O PDF consolidado v0.4 foi disponibilizado separadamente. Os arquivos Markdown aqui preservam as revisões v0.3 e v0.4; não constituem a importação integral do texto-base v0.2 ou do PDF. O código de aplicação não foi alterado; a geração documental v0.5 integra o CI central.

## Diretriz de testes

Implementar a lógica de FO-06 de verdade. Simular dependências por portas e adaptadores de laboratório: IAM/contexto, repositórios e unidade de trabalho em memória, CRM, catálogo, canal, clock, scheduler/outbox e telemetria. Distinguir evidências dos níveis L0–L3 das de L4–L5. Nenhuma conclusão sobre concorrência SQL, durabilidade, segurança real ou entrega externa decorre de mocks. Não permitir adaptadores de identidade de teste em produção.

## Referências de engenharia

- [V00-STD-002](../../standard/V00-STD-002.md) e seus modelos.
- V00-STD-001 v0.1, 72 critérios, 12 volumes e Stage Assembly v0.6 preservados.
- Novos requisitos, contratos, classes e testes permanecem especificações; nenhum teste de runtime foi executado.

Conflitos entre esta baseline e documentos antigos exigem reconciliação explícita.

## Revisão transversal v0.5 — 04/12/2026

- [Componentização dos sete volumes e implementação técnica](COMPONENTIZACAO-TRANSVERSAL-FO-06-v0.5.md).
- [Inventário modular candidato](MODULAR-REGISTRY-v0.5.json).
- [V00-STD-003](../../standard/V00-STD-003.md).

Esta revisão complementa v0.4. A fonte oficial é o repositório; PDF exclusivamente derivado. A camada textual histórica foi recuperada; a consolidação integral ainda exige reconciliação semântica e recuperação das fontes gráficas/editáveis. Não confundir inventário candidato com código ou release. G00 permanece pendente.

## Índice de trabalho modular v0.5

- [Fichas dos nove módulos](FICHAS-MODULARES-v0.5.md) — sete perspectivas por módulo.
- [Mapas de propriedade das dez vistas](DESIGN-MAPAS-FO-06-v0.5.md) — 10 wireframes duplos e 42 regiões de propriedade, não mockups finais.
- [Plano técnico dos 20 pacotes](IMPLEMENTACAO-PACOTES-v0.5.json) — paths, exports, dependências propostas, alinhados ao Core Host e Workspace React/Vite existentes.
- [Rastreabilidade RF/TST](RASTREABILIDADE-RF-TST-v0.5.json) — 23 RF, 36 TST; vínculos candidatos, sem execução.
- [Rastreabilidade CTR/CLS](RASTREABILIDADE-CTR-CLS-v0.5.json) — 18 contratos, 28 IDs históricos de classe preservados.
- [Rastreabilidade EAP/tasks](RASTREABILIDADE-TASKS-v0.5.json) — 29 grupos e 98 IDs, escopo candidato de impacto.
- [Auditoria estrutural](AUDITORIA-ESTRUTURAL-v0.5.json) — resultado de read-back, sem prova semântica/runtime.
- [Validador reproduzível](../../standard/tools/validate_modular.py).
- [Arquivo histórico recuperado](historical-v04/) — sete arquivos de texto extraído de toda a faixa 1–157, sem fontes gráficas originais. Referência histórica para reconciliação, não precedência sobre requisitos vigentes.
- [Matriz de metas vigente](MATRIZ-METAS-FO-06-v0.2.csv) e [planejamento por metas](PLANEJAMENTO-ORIENTADO-A-METAS-FO-06-v0.2.md).

**Pendências explícitas:** validar alocações semânticas, contratos internos e assinaturas em F00; aprovar desenhos definitivos, ADR de empacotamento/registry e DDL/ORM sem migração automática; recuperar fontes editáveis históricas e confirmar equivalência. Não declarar G00 ou código homologado. PDF completo somente após cobertura verificada, sempre derivado de revisão Git identificada.

## Complemento de detalhamento — revisão v0.5

- [Detalhamento de componentes](DETALHAMENTO-COMPONENTES-v0.5.json) — 56 unidades candidatas, com os 28 IDs CLS históricos alocados. 9 elementos visuais adicionais explicitados sem alterar escopo.
- [Geometria e propriedade de regiões](DESIGN-REGIOES-v0.5.json) — 42 regiões das dez vistas. Uma fonte para as duas representações de interface.
- [Contratos, dados e migrações](CONTRATOS-DADOS-MIGRACOES-v0.5.md) — 18 contratos públicos existentes, autoridade de dados, UoW e gates de persistência.
- [Releases e compatibilidade](RELEASES-COMPATIBILIDADE-v0.5.md) — SemVer, composição, publicação, compatibilidade, rollback e primeira prova de empacotamento proposta.

A norma e os registros acima são complementos da especificação histórica, ainda sujeitos a validação semântica. Os artefatos do CI de revisão são derivados da revisão Git efetivamente usada no checkout e não são fontes normativas. Não manter workflow de PR paralelo. 

## Coleção documental modular

A edição impressa passa a ser uma coleção de dez PDFs: FO-06 Overview e MOD-FO-06-01 a MOD-FO-06-09. Os sete assuntos são preservados como capítulos. O Overview mantém as informações integradas e proprietários de composição; cada manual projeta os registros do seu módulo e destaca suas regiões de interface e posição na arquitetura. Os nomes incluem IDs estáveis e revisão. O [padrão editorial](../../standard/PADRAO-EDITORIAL-PDF.md) estabelece a regra para os demais blocos. O [gerador da coleção](../../standard/tools/render_fo06_collection.py) executa no CI central, emitindo manifesto de cobertura com hashes e SHA. A coleção é candidata, não homologada. Não elimina a documentação histórica nem a necessidade de reconciliação de suas fontes gráficas e semânticas.

### Decisão editorial atualizada
A entrega impressa passa a ser **um único PDF integrado por partes**: Overview e nove módulos, todos com sete seções, índice geral, navegação interna e paginação contínua. Substitui a entrega de dez PDFs separados. O gerador existente foi adaptado para esse formato e fichas editoriais; os identificadores e registros canônicos permanecem intactos. A aprovação semântica e G00 ainda estão pendentes.

## Direção editorial
[Direção de arte e marcadores](DIRECAO-DE-ARTE-FO-06-v0.5.md). O PDF integrado passa a ser composto editorialmente; CI publica dados e matrizes repetitivas, não substitui o documento de leitura. A apresentação não altera o estado de engenharia.

## Identificação semântica e composição
[Catálogo de identificadores](CATALOGO-IDENTIFICADORES-v0.5.json) e [composição interna](COMPOSICAO-INTERNA-v0.5.json). [Norma local](IDENTIFICACAO-E-COMPOSICAO-v0.5.md). IDs históricos preservados; slots e escolhas de composição candidatos.

## Integração Block Shell
[Especificação](INTEGRACAO-BLOCK-SHELL-v0.5.md) e [registro de demandas](BLOCK-SHELL-v0.5.json). Cápsula lógica candidata sobre Core Host; perspectivas provedor/consumidor remetem ao mesmo contrato. Sem implementação ou deploy.

## Encadernação modular
A edição impressa reúne dez cadernos autônomos (00 Overview + 09 módulos), cada um com capa, sumário local e sete aberturas de seção. Páginas absolutas impressas e catálogo de consulta legível sem interação. A norma editorial geral define a encadernação; dados e fontes normativas permanecem inalterados.

## Views implementáveis
[Especificação de vistas e elementos](ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.md) e registro JSON; UI, recepção e processamento separados, com IDs de definição e ocorrência.

## Narrativas e planejamento
[Narrativas técnicas](NARRATIVAS-TECNICAS-v0.5.md) e [Volume 10 — Planejamento e Controle](VOLUME-10-PLANEJAMENTO-CONTROLE-v0.5.md). Alocação de sprints candidata, sem datas ou execução autorizada.

## Coleção modular e pranchas de interface
[Rotas candidatas das vistas](PRANCHAS-VIEWS-ESTADOS-v0.5.json), vinculadas à especificação dos elementos. Overview, nove módulos e planejamento geral em PDFs independentes; catálogo de consulta separado. As pranchas apresentam composição, estados e integração; cada módulo recebe recorte de impacto das tarefas originais, não nova alocação.

## Dimensão INF — revisão complementar v0.5-INF.1

[Demandas de infraestrutura por módulo](DEMANDAS-INFRA-FO-06-v0.5.json) é o registro proprietário das necessidades de execução nas sete áreas; [Syndes Infrastructure](../../global/infrastructure/README.md) é a vista global de capacidades e provimento. As portas e falhas seguem BLOCK-SHELL-v0.5.json. A ficha modular referencia a demanda correspondente, sem fixar servidor, região ou novo container. A aplicação das seis dimensões não aumenta escopo nem cria volume. Bindings, SLO, capacidade, RPO/RTO e evidências pendentes; nenhuma ativação. A projeção editorial, os diagramas de implantação e a validação automatizada da nova dimensão precisam ser reconciliados antes de publicar uma nova edição completa do PDF.
