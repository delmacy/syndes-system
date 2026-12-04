# V00 — Padrão editorial da representação impressa

Revisão candidata — 04/12/2026. Referência visual expressamente indicada pelo proprietário: FO-06 edição integrada v0.4 (01/12/2026). Aplica a todos os blocos; complementa V00-STD-003. O PDF não é fonte normativa.

## Requisitos de apresentação
- Preservar sete volumes, divisórias inteiras coloridas, cabeçalho temático, paginação geral, índice navegável e títulos hierárquicos. Não impor limite de páginas.
- Paleta de referência v0.4: negócio #725d48; arquitetura #1f4864; engenharia #1f5f44; design #725283; gerenciamento #967437; qualidade #39747c; operação #535d66. Texto do corpo em preto; cor em divisórias, linhas, diagramas, cards e cabeçalhos de tabela; contraste suficiente.
- Fichas independentes por módulo, pacote, componente, contrato e teste. Apresentar registros estruturados em campos legíveis, não dumps JSON, nem listas de linhas de extração de PDF. Agrupar tarefas com escopo idêntico preservando todos os IDs e mapa reverso.
- Cada volume possui vista integrada e índice modular. Layouts de interface: visão de usuário e mapa técnico com a mesma geometria, legenda de regiões, IDs e proprietário. Diagramas de dependência devem mostrar relações reais, não apenas caixas desconectadas.
- Não truncar campos ou omitir componentes para reduzir páginas. Evitar dividir ficha curta entre páginas; repetir cabeçalho em tabelas longas. Indicar N/A e lacunas reais, sem inventar dados.
- A edição v0.4 anexada preserva evidência visual histórica; não promovê-la a fonte normativa. Quando as fontes editáveis originais não estiverem disponíveis, o gerador deve declarar a limitação. Uma composição de leitura que incorpora páginas históricas deve identificar claramente suas origens e não ser apresentada como renderização integral reproduzível do checkout.
- Revisar visualmente o PDF gerado (capa, índice, divisórias, fichas, tabelas, diagramas, mapas, rodapés) antes de aceitar o artefato. Validação estrutural e sucesso do CI não substituem inspeção visual.
- Registrar SHA da revisão, estado e fonte do conteúdo. Alterações normativas exclusivamente no repositório.
