# FO-06 — Complementos de construção v0.1

> **Atualização vigente (01/12/2026):** a abordagem aprovada é o [Planejamento orientado a metas FO-06 v0.2](PLANEJAMENTO-ORIENTADO-A-METAS-FO-06-v0.2.md), com a [matriz de acompanhamento por metas](MATRIZ-METAS-FO-06-v0.2.csv). As referências de 16+2 e 28+6 semanas, slots e sprints fixos são estudos históricos não vinculantes. A EAP, as precedências, os critérios de aceite e os gates permanecem. G00 não foi autorizado por essa mudança.


01/12/2026. Proposta para revisão. Complementa a especificação v0.4, o Plano Diretor v0.2 e EAP/tasks v0.2 (29 pacotes, 98 tasks). Não substitui fontes nem altera metodologia, escopo, cronograma macro ou gates.

## Negócio e produto
Agendamento consistente, confirmação antecipada, check-in, comparecimento, liberação condicionada e encaixes. Operador/gestor e consumidor via canal autorizado; Platform Manager sem acesso automático. Nove módulos, RF-001–023, TST-001–036. Pagamento, capacidade coletiva, multi-recurso, recorrência, agenda externa autoritativa e portal público fora do recorte. Indicadores: conflitos ativos sobrepostos zero, confirmação por solicitações elegíveis, presença por classificados elegíveis, cancelados/não classificados separados; ocupação recuperada pela interseção da janela e intervalo efetivamente aproveitado sem dupla contagem; denominador zero N/A. Receita requer fonte financeira. G06 não comprova aceitação comercial. QST e metas continuam sujeitas à decisão.

## Arquitetura / engenharia
Preservar B06/B08: FO-06 vive no Front Office; CORE transversal, não décimo setor. Shell e FO-03/04 consomem portas. FO-02/05 fornecem referências de consumidor/serviço; FO-01 entrega/callback condicional; FO-10 projeções opcionais conforme catálogo. Booking é autoridade da ocupação; Resource/Policy/Availability e Configuration, Reminder, Confirmation, Attendance e Waitlist colaboram sem gravação direta entre módulos; liberação e nova reserva revalidam estado, revisão, autoridade e transação. Nenhuma seta implica microserviço. Adaptadores simulados por contrato, substituídos quando provedor real homologado. In-memory primeiro, PostgreSQL efêmero em G03; SQLite não é exigido. Domínio real; identidade, comunicação e outros provedores podem permanecer fake no lab. Versões e topologia real apenas no As-Built.

## Design: base mínima compartilhada
B10 recebe fichas VIEW candidatas, não páginas obrigatoriamente independentes. Adotar tokens semânticos, não cores dispersas; temas claro/escuro; customização por tenant futura sujeita a contraste. Usar componentes fundamentais Button, Input, Select, Dialog, Tabs, Table, Badge, Alert, Skeleton, Calendar e Wizard conforme recorte. shadcn/ui, Tailwind, CSS custom properties, Next.js como candidatos já considerados; não criar biblioteca completa antes das telas. WCAG 2.2 AA como alvo, contraste, teclado, foco visível, rótulos e feedback textual. Ação desabilitada não substitui autoridade do backend. Estados default, hover, pressed, focus-visible, disabled, loading, sucesso, erro e UNKNOWN quando aplicável; draft não é commit, loading não é sucesso e UNKNOWN exige reconciliação da mesma chave/payload.

| Vista candidata | Finalidade | Tasks existentes |
|---|---|---|
| VIEW-FO-06-001 | Dashboard com contexto, filtros e indicadores progressivos | 1.3.5-02, 1.5.4-02, 1.6.4-03 |
| VIEW-FO-06-002 | Agenda dia/semana/mês, lista alternativa | 1.3.5-02, 1.6.4-02 |
| VIEW-FO-06-003 | Nova reserva: consultar, selecionar, revisar e confirmar CTR-002; BTN-004 desabilitado até seleção | 1.3.5-03, 1.3.4-02 |
| VIEW-FO-06-004 | Detalhe: reserva, intenção, presença e condição independentes; cancelar/reagendar/check-in/proteger | 1.3.5-02, 1.5.4-02, 1.6.4-02 |
| VIEW-FO-06-005 | Recursos, serviços, disponibilidade e bloqueios | 1.3.1-02, 1.3.3-03 |
| VIEW-FO-06-006 | Wizard: contexto, recursos, disponibilidade, políticas, revisão e publicação | 1.3.5-03, 1.5.4-02, 1.6.4-02 |
| VIEW-FO-06-007 | Pré-confirmações: entrega, intenção, revisão e reconciliação | 1.5.2-02, 1.5.4-02 |
| VIEW-FO-06-008 | Check-in, ausência e correção autorizada e auditada | 1.5.3-02, 1.5.4-02 |
| VIEW-FO-06-009 | Fila, janela residual, proteção/liberação CTR-013, oferta CTR-016 e resposta CTR-017 por Booking/CTR-002 | 1.6.2-02, 1.6.3-03, 1.6.4-02 |
| VIEW-FO-06-010 | Indicadores, denominadores e filtros; N/A quando aplicável | 1.6.4-03, 1.6.4-04 |

IDs e composição visual candidatos a reconciliar com B10 em F00. Foundation visual integrada às tasks existentes 1.2.4-02 e 1.2.5-02; avaliar esforço e eventual mudança formal, não presumir trabalho sem custo. O PDF de complementos apresenta os dez wireframes e fichas de interação para aprovação; não equivale a design implementado. Nenhuma modificação de código, Figma ou CI neste registro.

## Gerenciamento
Preservar 16 semanas referenciais + 2 de reserva, F07 sem prazo. 98 tasks ainda sem estimativas. Registrar data zero, capacidade líquida humana, capacidade de agentes, custo, calendário, estimativa O/M/P e horas humanas/agente/espera separadas. Escolher sprint de duração aprovada, respeitar rede e gates, nivelar recursos e aprovar baseline executiva. Não atribuir prazo arbitrário. 1.1.2-02/03. As fontes EAP/tasks e PDFs completos permanecem no pacote de trabalho local, não importados por este registro.

## Qualidade
Todos os 36 TST são especificações não executadas. L0 docs; L1 domínio/clock; L2 componente real + fake; L3 API/browser reais; L4-dados PostgreSQL efêmero e garantias físicas em G03, ampliadas F04/F05; L4/L5 restantes em G07. Teste p95 TST-008 pendente de ambiente/meta. GitHub Actions como evidência oficial por SHA, versão, perfil e contrato. PASS exige resultado real; FAIL bloqueia; SKIP justificado não é PASS. Comparar simulador e provedor com mesma suíte, testes físicos/segurança adicionais e regressão. Sem fake em produção.

## Operação inicial
Runbook G06: checkout SHA, lockfile, perfil lab-memory/lab-postgres, migrations e fixtures sintéticas; CI build/smoke/test, relatório e encerramento de recursos. Verificar perfil e migrations em falha de inicialização. Para UNKNOWN reconciliar mesma chave; job/outbox revalida revisão/janela, evita duplicata. Rollback do lab descartável para SHA conhecido não comprova rollback produtivo. G06 entrega versão, artefato, evidências, limitações e inventário. G07 definir provedor, rede, IAM real, segredos, observabilidade, alertas, backups/restore, RPO/RTO/SLO, retenção e responsáveis; sem deploy/restore declarado.

## Governança e entregas
Aplicar CFG-SYNDES-001 (As-Designed → As-Built). O caderno PDF de 27 páginas e pacote de fontes/CSV foram produzidos para revisão e acompanhamento físico. Este registro textual é uma síntese versionada da revisão, não upload integral dos PDFs. Não altera os arquivos anteriores ou a aplicação.

## Atualização de gerenciamento — 01/12/2026

Consultar [Planejamento Executivo FO-06 v0.1](PLANEJAMENTO-EXECUTIVO-FO-06-v0.1.md) e [Matriz Executiva das 98 tasks](MATRIZ-EXECUTIVA-FO-06-v0.1.csv). A proposta detalha PERT, precedências, caminho crítico, sprints e gates; mantém a aprovação da baseline pendente em G00. O referencial de 16 + 2 semanas continua histórico; o cenário nivelado candidato é de 28 + 6 semanas. Não representa implementação ou homologação.

## Agendas individuais e gestão multiprofissional — esclarecimento aprovado em 01/12/2026

Registro incorporado à edição integrada do PDF v0.4, páginas 2, 6, 15, 54 e 57. Esclarece o recorte existente B01/B02/B06/B07/B10, ARC-FO-06-002 e VIEW-FO-06-002/005; não cria requisito, módulo, task ou gate.

### Negócio, arquitetura e informação
- O cliente da plataforma (Organization / Workspace autorizado) pode habilitar múltiplos recursos agendáveis. FO-06 é uma capacidade compartilhada no contexto autorizado, não uma instalação por profissional.
- Resource representa um profissional ou ativo exclusivo. Cada recurso possui vínculos a serviços, disponibilidade, horários, bloqueios e reservas. Booking é autoridade da ocupação e vincula um consumidor, serviço, recurso e intervalo.
- User é identidade de acesso (IAM); Professional é prestador de serviço, com ou sem login; Resource é a unidade agendável do FO-06; Booking é o compromisso. São responsabilidades distintas, não obrigatoriamente quatro tabelas novas. O FO-06 não duplica cadastro de pessoas; vínculos e autoridade são resolvidos pelo CORE e fontes responsáveis.
- A agenda empresarial consolidada é uma projeção das reservas e disponibilidades individuais autorizadas, sem agenda paralela nem duplicação de reservas. Atendimentos simultâneos em recursos distintos são permitidos; sobreposição ativa no mesmo recurso exclusivo é rejeitada.
- Consultar disponibilidade de profissional preferido ou de recursos elegíveis para o serviço; selecionar e revalidar um recurso na criação da reserva. Consulta não garante reserva.
- Parâmetros empresariais e configuração individual coexistem. Herança, precedência e identidade do mesmo profissional entre workspaces/organizações ainda requerem definição com CORE; evitar duplicação de identidade que permita dupla ocupação. Nenhuma regra de herança foi aprovada por este esclarecimento.

### Design e verificação
VIEW-FO-06-002: alternar agenda individual e consolidada autorizada; na vista diária multiprofissional, colunas representam recursos e linhas representam horários. Exemplo sintético:

| Hora | Profissional A | Profissional B | Profissional C |
|---|---|---|---|
| 09:00 | Consulta | Livre | Implante |
| 09:30 | Retorno | Avaliação | Implante |
| 10:00 | Livre | Livre | Bloqueado |

VIEW-FO-06-005: configurar serviços habilitados, disponibilidade e bloqueios por recurso. Preservar validação, revisão e publicação autorizadas; interface não substitui controle no backend. Dados ilustrativos; layout sujeito à homologação na aplicação.
Referências: RF-001/002/003/006/007, RN-FO-06-001/002, MOD-01/02/03/04/05, tasks 1.3.1-02, 1.3.3-03, 1.3.5-02/03 e 1.6.4-02. Na verificação existente, demonstrar dois recursos com reserva simultânea válida e rejeição de sobreposição no mesmo recurso; consulta filtrada e consolidação autorizada sem duplicação; profissional sem login pode receber reserva por operador autorizado. São exemplos de aceite dos requisitos existentes, não novos TST numerados ou testes executados.

### Limites preservados
Uma reserva ocupa um único recurso exclusivo. Reserva que requer simultaneamente profissional, auxiliar e equipamento, capacidade coletiva, rodízio/balanceamento automático e priorização comercial de profissionais não passam a integrar a baseline por este registro. A arquitetura não obriga a existência de profissional quando o recurso reservado for um ativo. Mantidos 9 módulos, 23 RF, 36 TST, 29 pacotes, 98 tasks, G00–G07 e planejamento por metas. G00 permanece pendente; nenhuma implementação/homologação declarada.
