# FO-06 — Identificação semântica e composição

## Identificação
Preservar a chave canônica imutável. Exibição editorial: ID:TAG (ex.: MOD-FO-06-03:BOOKING, UI-FO-06-03-01:BOOKING-CALENDAR). TAG em maiúsculas e kebab-case, nome/símbolo em campo próprio. Em tabelas estreitas apresentar ID e nome em linhas distintas. Tags categorizam; flags são metadados mutáveis, nunca parte da chave: CANDIDATE, OWN, BLOCK_SHARED, HISTORICAL_SPEC, NOT_RUN, NO_DIRECT_UI, IMPACT_SCOPE. Qualificar REG por VIEW. TASK/EAP têm namespace de catálogo sem renumerar tarefas. Não confundir vínculo de impacto com propriedade. Alterações futuras de nome preservam histórico de alias.

## Decomposição
Tela → região → componente de domínio → elementos/slots internos → primitivas/adapters/bibliotecas. Pacote → componente → CLS e métodos → porta/contrato → dependências e exports públicos. Indicar origem: própria do módulo, compartilhada do bloco, compartilhada Syndes fora do bloco, terceiro. Exports observados não comprovam imports. Não inventar classes internas de dependências. Slots e adapters candidatos não ampliam escopo funcional. Figuras SVG e fichas remetem às fontes canônicas.

Catálogo: CATALOGO-IDENTIFICADORES-v0.5.json. Complemento de composição: COMPOSICAO-INTERNA-v0.5.json.


Diagramas: 32 árvores internas de UI, 20 bibliotecas, 10 árvores de vista em assets/svg/composition. Catálogo de aliases atualizado com slots e figuras.

## Aplicação na edição de leitura
Apresentar símbolo ou nome junto ao código no contexto de leitura. Nas páginas preservadas e tabelas densas, associar os IDs ao registro exato do índice semântico por links internos; usar legenda contextual onde houver espaço, sem sobrepor conteúdo. Não alterar as chaves, flags ou dados para caber no layout. Verificar cobertura, unicidade, referências de slots, composição acíclica, alocação de classes, dependências de pacote e arquivos SVG no CI. A verificação é documental, não comprova implementação.

## Badges por extenso — aplicação obrigatória na revisão editorial
Cada código estável deve aparecer associado à tag semântica integral; renderizar badges independentes de dimensão, origem e estado. Dimensões: FRONTEND, BACKEND, DATA, INFRASTRUCTURE, INTEGRATION, CROSS-CUTTING; não usar siglas como tags impressas. Ex.: MOD-FO-06-03 / BOOKING; UI-FO-06-03-01 / BOOKING-CALENDAR / FRONTEND / OWN (próprio do módulo). Flags e tags não substituem IDs; apresentar significado de flags quando necessário, preservar propriedade e estado do registro. Nas árvores de UI e bibliotecas, manter a associação com cada componente, slot, classe, porta, contrato e dependência aplicáveis, distinguindo definição e ocorrência. Em pranchas densas ampliar ou quebrar layout preservando geometria e referências. A aplicação gráfica nos SVGs e PDFs permanece pendente de revisão; não considerar este registro prova de renderização.
