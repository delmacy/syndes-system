# Syndes Digital Workforce — Força de Trabalho Digital

**Identificador:** EVOL-DWF-001 (registro de evolução, não ID de bloco)  
**Data:** 2026-12-01  
**Estado:** melhoria futura registrada a pedido do responsável do projeto; concepção candidata, sem autorização de construção ou alteração do catálogo.

## Contexto e finalidade
A expansão incremental da Syndes exige capacidade de construir, sustentar e melhorar os blocos em operação. A proposta é mobilizar agentes especializados conforme a demanda, com gestão tecnológica central pela Syndes e oferta de assistentes operacionais ("pupilos") aos clientes. A própria Syndes poderá validar primeiro a capacidade na engenharia interna, antes da oferta comercial.

## Separação de responsabilidades
- **Syndes:** gerência e orquestração dos agentes, seleção de modelos, provisionamento, ferramentas, avaliação, qualidade, segurança, troubleshooting, custo e evolução. Agentes gestores e técnicos são de uso interno; não transferir sua autoridade administrativa aos clientes.
- **Clientes:** contratar/habilitar assistentes especializados, fornecer contexto empresarial autorizado, configurar políticas do negócio, supervisionar resultados e aprovar ações sensíveis. Assistentes atuam no contexto autorizado da organização/workspace, usando capacidades contratadas.
- **Motor compartilhável:** orquestração, filas, estado de execução, delegação, ferramentas e controle de recursos; posicionamento no CORE é hipótese de arquitetura, não decisão física. Separar planos de controle e execução, identidades, credenciais e dados internos dos contextos de clientes. Gerência central não concede acesso irrestrito aos dados dos tenants.

## Concepção funcional candidata
Distinguir cargo, perfil de competências, identidade operacional do agente, instância temporária de execução, modelo de IA e task. A "contratação" é provisionamento lógico de capacidade digital sob demanda, não vínculo empregatício. Perfis persistentes podem ter instâncias efêmeras, mobilizadas conforme volume, prioridade, complexidade, orçamento e capacidade de supervisão.
Capacidades candidatas: catálogo/registro, perfis, seleção e contratação lógica, ciclo de vida, delegação de tarefas, orquestração, conhecimento, governança, avaliação e FinOps. A decomposição em módulos ainda não foi aprovada.

## Sustentação e melhoria supervisionada
Combinar busca textual e semântica, metadados e grafo de dependências, documentação, código, testes, histórico e telemetria autorizada. Linhas reativa (diagnóstico e correção), preventiva (riscos e degradação) e evolutiva (propostas de melhoria). Fluxo: detectar → investigar → reproduzir → propor alteração em ambiente isolado → testar → revisar/aceitar → publicar controladamente → monitorar e registrar aprendizado. Autonomia de investigação não implica autoridade de alteração; mudanças de contratos, regras de negócio, acessos e produção exigem controles proporcionais ao risco. Preservar isolamento multi-tenant, minimização de dados, auditoria e limites de ferramentas/custo; acesso por contratos autorizados, sem escrita direta irrestrita no banco. Correções devem gerar testes de regressão quando aplicável.

## Oferta e evolução
Assistentes dos clientes podem compor capacidades existentes: recepcionista digital (Comunicação, CRM, Atendimento, IA, Catálogo, Agendamento), comercial, administrativo, financeiro e operações, conforme blocos disponíveis e homologados. O software fornece ferramentas; o assistente opera essas ferramentas sob autoridade empresarial. A contratação de assistentes é uma oferta candidata, sem preço ou prazo definidos.
Sequência sugerida: rastreabilidade documental e testes → observabilidade e incidentes → busca híbrida e troubleshooting assistido → agentes internos supervisionados → extração de orquestração reutilizável → assistentes comerciais isolados e homologados. Evitar construir um orquestrador universal antes da demanda real.

## Impactos, limites e próxima revisão
Reconciliar com o catálogo vigente de 107 blocos e os setores Pessoas, Tecnologia, Governança, FO-04 e CORE; verificar sobreposições e decidir posteriormente se será bloco próprio, capacidade transversal ou extensão existente. Não reservar ID setorial, criar décimo setor, alterar a contagem de blocos, ampliar FO-06, alterar EAP/gates, nem declarar implementação. Revisitar quando houver necessidade comprovada de mobilização/sustentação ou evolução comercial de assistentes. Sem compromisso temporal, em conformidade com o planejamento por metas.

## Referências
- [Baseline de engenharia](../../README.md)
- [Planejamento orientado a metas](PLANEJAMENTO-ORIENTADO-A-METAS-v0.1.md)
- [Composição modular e CORE](../../../engineering/ADR-COMPOSICAO-MODULAR-CORE-20261111.md)
- [Busca para agentes](../../../standards/BUSCA-PARA-AGENTES.md)
- [FO-06 — planejamento por metas](../../blocks/FO-06/PLANEJAMENTO-ORIENTADO-A-METAS-FO-06-v0.2.md)
