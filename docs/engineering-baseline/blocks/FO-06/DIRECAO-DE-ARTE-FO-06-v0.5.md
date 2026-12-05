# FO-06 — Direção de arte e contrato de representação editorial v0.5
Estado: proposta editorial; não altera RF, CTR, CLS, VIEW, TST, TASK, gates ou limites de escopo.

## Regra de autoridade
As fontes textuais e registros estruturados versionados no Git continuam sendo absolutos. Design é uma camada de interpretação visual, não uma segunda especificação. O PDF integrado é composto editorialmente, com 00 Overview e 01–09 módulos, sete perspectivas por parte. Não regenerar automaticamente toda a obra. A automação serve aos anexos/matrizes repetitivos (EAP, tarefas, dependências, planejamento por metas, sprints quando efetivamente definidos, inventários e listas de evidências). Sem cronograma/sprint fictício; não confundir estimativa ou estado candidato com execução. O designer seleciona composições, textos explicativos e figuras a partir das fontes; qualquer nova interpretação de negócio deve retornar ao Git antes de publicação.

## Marcadores
Usar comentários Markdown <!-- DESIGN: id=...; mode=editorial|auto; source=...; intent=... -->. O marcador é instrução não normativa, não texto impresso. As IDs de figura são estáveis; nas figuras identificar fonte, foco, relação e caráter candidato. A mesma geometria de tela deve servir à versão de usuário e de engenharia. Em caso de componente sem UI própria, mostrar a superfície consumidora sem atribuir-lhe propriedade indevida. Não repetir um diagrama genérico como substituto de explicar a responsabilidade.

## Guia visual
A4 branco, margens generosas, texto preto, títulos em escala clara, tipografia sem serifa profissional, elementos vetoriais e cor temática restrita a linhas, painéis e figuras. Paleta: negócio #725d48, arquitetura #1f4864, engenharia #1f5f44, design #725283, gerenciamento #967437, qualidade #39747c, operação #535d66. Capa e aberturas com composição editorial própria. Páginas de leitura incluem títulos assertivos, frase de síntese, fluxos desenhados com relações e direção identificadas, cartões com poucas informações por unidade, exemplos rotulados quando ilustrativos. Evitar despejo de JSON, Mermaid literal, páginas vazias, caixas sem relação e tabelas como substituto de explicação. Usar tabelas repetíveis em anexos técnicos com cabeçalho repetido e IDs completos; não omitir nenhum dado pertinente. Cada módulo: mapa de posição, responsabilidades e limites, arquitetura de colaboração focal, diagrama de comportamento/invariante, composição UI focal (N/A se necessário), metas, testes e operação. Não inventar telas definitivas. Diagramas devem usar os mesmos dados de DESIGN-REGIOES e relações de COMPONENTIZACAO/FICHAS, não um grafo alternativo.

## Caderno editorial — figuras e páginas projetadas
| ID | Assunto | Instrução visual | Fonte canônica |
|---|---|---|---|
| FIG-FO06-OV-01 | Negócio | Jornada de agendamento: configuração → disponibilidade → reserva → comunicação/intenção → chegada; encaixe condicional, sem liberação por silêncio | COMPONENTIZACAO-TRANSVERSAL, revisões v0.3/v0.4 |
| FIG-FO06-OV-02 | Arquitetura | 9 módulos em grupos funcionais, conexões orientadas e composição UoW; diferenciar colaboração de dependência de import | COMPONENTIZACAO-TRANSVERSAL seção 02 |
| FIG-FO06-OV-03 | Engenharia | UI/SDK/contratos/host/servidores/portas; separar ocupação e efeitos externos | IMPLEMENTACAO-PACOTES, CONTRATOS-DADOS-MIGRACOES |
| FIG-FO06-OV-04 | Design | 10 vistas, wireframe de usuário e propriedade com geometria compartilhada; identidade e estados | DESIGN-REGIOES, DETALHAMENTO-COMPONENTES |
| FIG-FO06-OV-05 | Gerenciamento | Sequência de metas/gates; lista de tarefas e precedências automatizada; sem datas ou sprints inventados | MATRIZ-METAS, PLANEJAMENTO-ORIENTADO-A-METAS |
| FIG-FO06-OV-06 | Qualidade | Camadas L0–L5; separar prova documental, lab e integração real | RASTREABILIDADE-RF-TST, revisões vigentes |
| FIG-FO06-OV-07 | Operação | pacote → composição → gate → implantação; rollback compatível | RELEASES-COMPATIBILIDADE |
| FIG-FO06-M01 | Resource | Profissional/recurso, serviço habilitado, disponibilidade; identidade externa | FICHAS MOD-01 |
| FIG-FO06-M02 | Availability | Faixa temporal, bloqueios e ocupação; consulta não garante reserva | FICHAS MOD-02 |
| FIG-FO06-M03 | Booking | Transação com revalidação, commit único, conflito/UNKNOWN e preservação do original | FICHAS MOD-03; CONTRATOS-DADOS-MIGRACOES |
| FIG-FO06-M04 | Policy | Política versionada → avaliação → decisão, sem mutação | FICHAS MOD-04 |
| FIG-FO06-M05 | Configuration | Rascunho → validar → publicar atomicamente, versão esperada | FICHAS MOD-05 |
| FIG-FO06-M06 | Reminder | Planejar, revalidar, enviar via FO-01, reconciliar; falha não cancela | FICHAS MOD-06 |
| FIG-FO06-M07 | Confirmation | Intenção/revisão separadas da presença; silêncio não classifica ausência | FICHAS MOD-07 |
| FIG-FO06-M08 | Attendance | Check-in/classificação/correção; não reocupar liberação | FICHAS MOD-08 |
| FIG-FO06-M09 | Waitlist | Janela, elegibilidade, oferta não bloqueante, aceite por Booking/UoW | FICHAS MOD-09 |
| AUTO-FO06-TASK | Gerenciamento | Tabela de 98 tarefas, grupos, metas, gate, precedência e papel; impressão por módulo via escopo de impacto | MATRIZ-METAS, RASTREABILIDADE-TASKS |

## Aceite editorial
Verificar cobertura de IDs, provenance, legibilidade de páginas representativas e navegação. Os dados técnicos permanecem candidatos. Qualidade estética exige avaliação humana; CI verifica apenas estrutura, integridade, dados e geração da parte repetitiva. O PDF editorial não é substituído por artefato automático.

## SVGs vetoriais versionados
As figuras foram realizadas em SVG editável, com título/descrição, setas, sem imagens raster e sem scripts. [Catálogo de figuras](assets/svg/CATALOGO.json) registra fontes e variantes. O destaque de módulo reutiliza a topologia da figura geral e as coordenadas de DESIGN-REGIOES. Usar os arquivos SVG diretamente no PDF em vetor; Mermaid permanece apenas como representação lógica auxiliar. Não usar os desenhos como autoridade normativa. O aceite visual exige revisão do PDF renderizado.

## Identificação visual por badges
Aplicar o padrão editorial confirmado: código estável + tag semântica completa + badges de classificação independentes, com texto preto, contraste, borda/fundo temático discreto e legenda. Dimensões por extenso: FRONTEND, BACKEND, DATA, INFRASTRUCTURE, INTEGRATION, CROSS-CUTTING. Não reduzir a siglas em figuras, fichas ou tabelas. Distinguir propriedade/origem e estado; manter os valores reais do catálogo e não inventar marcações. Usar texto vetorial pesquisável; ampliar pranchas ou repartir regiões quando necessário para preservar leitura. Validar em PDF renderizado, não apenas no Markdown.
