# Planejamento de construção orientado a metas — v0.1

01/12/2026 — Diretriz global de gerenciamento aprovada quanto à abordagem pelo responsável do projeto. Não aprova automaticamente escopos, gates, orçamentos, decisões de engenharia ou cronogramas de blocos.

## 1. Finalidade
A Syndes evolui incrementalmente por blocos de capacidades (107 previstos, 9 setores). O planejamento ordena metas e dependências; prazo é variável de observação e previsão, não requisito de aceite. Não multiplicar a estimativa de um bloco pelos demais. Reutilização de fundações deve ser medida, não presumida.

## 2. Níveis
Programa Syndes → roadmap de capacidades → bloco → metas (gates existentes) → pacotes EAP → tasks → evidências. Preservar IDs, precedências, requisitos, critérios e fontes oficiais. Cada bloco possui roadmap de metas; integração entre blocos é explicitamente dependente dos provedores reais. Manter roadmaps de produto, engenharia e comercial distintos; lançamento comercial exige validação própria, não conclusão dos 107 blocos.

## 3. Execução incremental
- Selecionar o próximo incremento pela dependência aceita, questões bloqueantes resolvidas, capacidade e orçamento disponíveis. Um ciclo de entrega termina por aceite ou replanejamento explícito, não por data arbitrária.
- Revisão semanal como cadência candidata de controle, não duração obrigatória de ciclo. Registrar impedimentos, decidir desbloqueio, reestimar apenas trabalho próximo e ajustar limite WIP à capacidade real. Respeitar gates; sem bypass.
- Pronto: fontes/contratos e escopo identificados, dependências aceitas, critérios de verificação claros, decisões bloqueantes resolvidas.
- Concluído: critérios cumpridos, testes e evidências por SHA/ambiente/versão, revisão e aceite registrado. Merge não é homologação. Estados NI, pronto, em execução, bloqueado, em verificação, aceito; falha devolve à execução.
- Controles transversais se mantêm enquanto a construção está aberta; encerramento ao gate final previsto. Não usar controles recorrentes como predecessores impossíveis.
- Medir H/A/W efetivos, tokens, custo, CI, retrabalho, lead time (liberação a aceite), cycle time (início a aceite), throughput (aceites por período), first pass yield (aceites na primeira verificação / verificações iniciais), tempo bloqueado, custo por entrega e reúso (itens reutilizados / itens elegíveis; definir denominador por bloco). N/A se denominador zero. Separar dados medidos de estimados.
- Acompanhar progresso por gate e contagem de tasks aceitas (não pondera esforço); aprovação de gate é decisão independente. Datas são registradas como ocorrido; previsões e PERT opcionais para trabalho próximo, cenários de capacidade não vinculantes. Prazos contratuais/comerciais, quando existirem, exigem planejamento separado.
- Baseline de metas registra entregáveis, dependências, critérios, responsáveis, limites de recursos e riscos; nenhuma duração total obrigatória. Mudança de escopo, contrato ou gate requer decisão rastreável. Manter ciclo As-Designed → As-Built.

## 4. Evidências e operação
Fontes versionadas no GitHub; PDF de acompanhamento é representação. Registrar aceite explícito, SHA, evidência CI, desvios, decisão e versão. A aprovação desta diretriz não declara tasks executadas ou testes aprovados.
