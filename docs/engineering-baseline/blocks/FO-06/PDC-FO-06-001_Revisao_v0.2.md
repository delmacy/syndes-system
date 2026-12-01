# PDC-FO-06-001 — Revisão do plano diretor v0.2.0

Data: 01/12/2026. Decisão DEC-PDC-FO-06-001: aprovada quanto ao princípio construtivo na conversa; plano macro, durações e contratos específicos ainda sujeitos à revisão. Complementa o Plano Diretor v0.1 e a [especificação v0.4](Syndes_FO-06_Revisao_Encaixes_Testes_v0.4.md), especialmente B06/B08/B11/B12. V00-STD-001/002 e Stage Assembly v0.6 permanecem inalterados.

## Regra construtiva transversal

Em cada fronteira entre blocos ou módulos, especificar o contrato e sua versão antes de construir o consumidor. Implementar somente as dependências necessárias ao recorte. O simulador deve representar a semântica observável do contrato, incluindo dados, comandos, consultas, eventos, estados e transições, erros, autoridade, pré/pós-condições, efeitos persistentes, temporalidade, concorrência e idempotência aplicáveis. Não simular as funcionalidades do módulo em construção. O consumidor e provedor reais podem ter implementações internas distintas do simulador, desde que preservem as garantias contratuais. O contrato aprovado é fonte de verdade, não o fake.

Portas e adaptadores substituíveis via composition root; manter perfis de laboratório e real separados. Nenhuma identidade ou dado arbitrário de cliente deve ser aceito como autenticação real. Fakes permanecem disponíveis em testes isolados e não podem ser carregados no perfil produtivo. Fixtures sintéticas, clock controlado, falhas e respostas programadas; sem chamadas externas reais em suítes isoladas.

## Homologação de substituição

Contrato versionado → simulador conforme → consumidor real → provedor real → mesma suíte contratual → integração real e regressão → decisão registrada e troca do adapter. O contrato deve ter exemplos positivos e negativos e oráculos independentes da implementação. Comparar comportamento observável e invariantes, não exigir igualdade de IDs aleatórios ou detalhes internos. Em divergência, corrigir implementação ou versionar contrato mediante revisão de impacto e aprovação; não alterar oráculo para passar. Registrar versão, SHA, perfil, execução Actions e evidências. Testes de contrato não provam automaticamente atomicidade, isolamento, infraestrutura, desempenho ou recuperação real; executar verificações adicionais aplicáveis.

Substituir dependências assim que o provedor real estiver disponível e homologado. A troca é gate recorrente da fronteira afetada, não atividade exclusivamente final. Se o provedor ainda não existe, aceite isolado é permitido com dependência simulada explicitamente registrada. Rejeição de troca não implica descartar toda homologação isolada anterior; registrar impactos e preservar perfil de laboratório conhecido. Reversão em ambiente integrado exige procedimento compatível com dados e versão, nunca ativar fake em produção.

## Ajustes dos gates (sem alterar fases)

| Gate | Condição complementar |
|---|---|
| G00 | Aprovar recorte e regra contract-first; registrar contratos candidatos e responsáveis a definir. |
| G01 | Portas versionadas, composition root, fakes comportamentais, fixtures, clock e primeira suíte comum no CI. |
| G02–G05 | Para cada módulo/fronteira: contrato, simulador e consumidor real verificados; quando provedor real disponível, homologar substituição e regressão antes de ativar. |
| G03 | Reutilizar suíte comum para fake e PostgreSQL efêmero; acrescentar testes físicos SQL, locks, constraints, rollback, replay e restart aplicáveis. |
| G06 | Nove módulos reais do recorte, L0–L3 e L4-dados aplicáveis, documentação rastreável e inventário de dependências ainda simuladas e trocas aprovadas. |
| G07 | Consolidar integrações restantes, L4/L5 aplicáveis, segurança/operação reais e ausência de fakes em produção. Não adiar substituições viáveis até F07. |

Cronograma macro mantido: F00–F06, 16 semanas referenciais + 2 de reserva indicativa; F07 sem prazo, condicionado a provedores restantes. Não há estimativa por tarefa nem alteração de escopo funcional. A data zero, capacidade e durações aguardam aprovação. CI oficial via GitHub Actions, resultados PASS/FAIL/SKIP justificado/não executado por perfil e SHA. R03: divergência fake/real bloqueia substituição. Controle de mudanças permanece vigente.

## Ficha de acompanhamento (por fronteira e revisão)

| Campo | Registro |
|---|---|
| Consumidor / módulo | |
| Provedor / módulo | |
| ID e versão do contrato | |
| Simulador → implementação real | |
| SHA / execução Actions / baseline | |
| Resultado da suíte comum, fake e real | |
| Evidência de integração real e regressão | |
| Divergências, limitações e riscos | |
| Decisão (pendente/aprovada/rejeitada/revertida) | |
| Responsável / aprovador | |
| Data / fase / gate | |
| Perfil anterior, recuperação e condição de reversão | |

A ficha não substitui testes. Revisar em cada incremento e gate. A aprovação da regra não significa que qualquer implementação já exista.

## Controle documental

PDF Plano Diretor v0.2: 13 páginas, 70 campos preenchíveis; preserva cronograma e registros anteriores e acrescenta pp. 11–13 (regra, gates e ficha). Esta revisão textual registra a decisão no GitHub. Nenhuma tarefa, subtarefa, sprint, código ou workflow é criado por este documento.
