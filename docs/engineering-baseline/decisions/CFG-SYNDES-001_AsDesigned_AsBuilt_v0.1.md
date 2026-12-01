# CFG-SYNDES-001 — Ciclo de vida documental

Data: 01/12/2026. Princípio As-Designed / As-Built autorizado pelo proprietário na conversa; fichas e pormenores propostos para revisão. Não altera V00-STD-001/002, Stage Assembly v0.6, 30 volumes globais, 12 por bloco ou 72 critérios.

## Sete grupos de acompanhamento
1. Negócio e Produto: necessidades, recorte, valor, limites e medidas (B01–B02 e negócio global).
2. Arquitetura: contexto, vistas, domínios, composição, topologia (B06/B08/B11 e arquitetura global).
3. Engenharia: requisitos, processos, regras, estados, contratos, dados, componentes (B01–B12).
4. Design: tokens, temas, componentes, vistas, interação e acessibilidade (B10 e padrão global).
5. Gerenciamento: PDC, EAP, tasks, capacidade, estimativas, sprints, cronograma e controles.
6. Qualidade e Homologação: TST, oráculos, suites, evidências e gates (B12).
7. Operação e Sustentação: reprodução, implantação, observação, incidentes, recuperação, continuidade (B11/B12).

São perspectivas e divisórias para fichário, não novos volumes. Cada informação mantém uma fonte canônica; demais documentos referenciam IDs e versões. PDF é representação de trabalho para impressão, sem constituir fonte paralela independente do GitHub.

## Estados documentais
As-Designed: concepção e especificação, incluindo propostas. Baseline: recorte/contratos/decisões aprovados com QST classificadas. As-Developed: cada alteração relevante vinculada a task, PR/commit, item de baseline, justificativa, impacto e decisão. As-Tested: evidências CI por SHA, perfil, contrato, oráculo e resultado. As-Built: consolidação do release homologado, não cópia automática do código nem substituição do histórico. As-Maintained: correções, novas versões, configurações, incidentes e evidências efetivas.

Alterações de requisito, contrato, estado, arquitetura, comportamento visível, persistência ou segurança exigem revisão de impacto e decisão; refatoração sem efeito observável pode ser registrada no PR. Não ajustar teste para legitimar divergência sem revisão do contrato. O histórico da baseline original permanece. Gate reconcilia previsto x realizado e aceita ou corrige desvios. Atualizar durante a construção, não deixar tudo para o encerramento.

## Aplicação FO-06
G06: As-Built isolado, nove módulos, perfis lab-memory/lab-postgres, inventário de provedores simulados/reais, artefato reproduzível, matriz de conformidade, resultados, limitações, aprovação. G07: As-Built integrado, dependências reais homologadas, topologia efetiva, segurança, recuperação e operação; nenhuma produção com fake. F07 sem data, não bloqueia G06. 1.1.3-02 mantém controle por incremento; 1.7.1-01/02 e 1.7.4-01/02 consolidam. Não criar novas tasks por mera existência da ficha.

## Ficha de mudança
ID, data, origem, baseline, item afetado, previsto, realizado, motivo, impacto, alternativas, decisão/aprovador/data, PR/SHA/Actions, evidência, recuperação/reversão.

## Ficha As-Built
Gate, versão, data, baseline As-Designed, release SHA/artefato/digest, responsáveis, ambiente, perfil, banco/migrações, relatório CI, riscos, limitações e divergências aceitas. Inventário por provedor: CORE, IAM, FO-02, FO-05, FO-01, FO-03/04, FO-10, persistência/UoW, jobs/outbox; contrato/versão, fake/real e evidência. Ficha de conformidade por item RF/RNF/CTR/VIEW/TST, task, símbolo/caminho, provedor anterior/atual, oráculos fake/real, integração/regressão, divergência/QST/ADR, SHA, decisão e reversão. Resultado não avaliado, conforme, divergente ou N/A justificado. Aprovado/rejeitado/pendente/revertido para substituições. Não registrar PASS sem execução. Em ambiente real, reversão compatível com dados, nunca ativar fake.
