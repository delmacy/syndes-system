# FO-06 — Introduções técnicas por volume e área

## Volume 00 — Overview

### 01 — Negócio e Produto

A Central de Agendamento coordena o uso de recursos individuais, especialmente profissionais e ativos exclusivos. Um consumidor solicita um serviço; o operador identifica o recurso elegível e consulta os intervalos. A reserva representa a ocupação efetiva somente depois de um comando autorizado e confirmado. A comunicação anterior ao atendimento, a intenção do consumidor e a chegada são dimensões distintas. A fila de interessados pode recuperar horários apenas quando a política de liberação permitir, sem prometer uma vaga já ocupada.

### 02 — Arquitetura

O bloco reúne nove módulos com autoridade delimitada. Resource descreve quem ou o que pode ser agendado; Availability calcula intervalos; Booking controla a ocupação. Policy avalia regras e Configuration publica versões. Reminder planeja comunicações, Confirmation recebe intenção, Attendance registra presença e Waitlist coordena ofertas. O Core Host provê identidade, escopo e portas pelo Block Shell. Os cadastros de consumidor, serviço e canal continuam sob seus provedores; o bloco troca referências e eventos em vez de copiar autoridades.

### 03 — Engenharia

A entrada nasce na interface ou em um consumidor autorizado da API. O SDK e os contratos transportam referências, intervalo, revisão e chave de operação; o adapter valida o contexto e entrega o comando ao caso de uso. As entidades verificam invariantes, e a unidade de trabalho persiste a reserva, histórico, idempotência e outbox conjuntamente quando aplicável. Consulta e projeção não têm autoridade para gravar ocupação. As estruturas de campos, tipos finais e migrações ainda exigem reconciliação; as fichas técnicas indicam as fronteiras, não um DDL executado.

### 04 — Design

A interface é composta pelas dez vistas de agenda, configuração, reserva, confirmação, presença, fila e indicadores. Cada região aponta para componentes reutilizáveis e cada ocorrência de campo, botão ou estado tem código próprio. O usuário trabalha no Workspace, enquanto os componentes consomem contratos; nem a seleção na tela nem a visibilidade de um botão concedem acesso. Os wireframes anotados explicam a composição e as fichas ligam ações ao processamento. A apresentação definitiva e bindings pendentes dependem de homologação.

### 05 — Gerenciamento

A construção segue metas verificáveis: fechar o recorte, preparar a fundação, implementar a agenda essencial em memória, comprovar persistência PostgreSQL, incorporar comunicação e comparecimento, recuperar ocupação e homologar o laboratório. O Volume 10 organiza as mesmas tarefas e precedências em sprints candidatos, sem impor prazo total. A passagem de um gate requer evidência dos critérios e predecessores; não equivale ao simples fim de um sprint.

### 06 — Qualidade

A qualidade é demonstrada em camadas. A especificação é verificada primeiro; os testes de domínio e componente provam invariantes, os de API e interface confirmam integração, e o laboratório PostgreSQL verifica atomicidade e concorrência. As integrações reais pertencem ao gate posterior. Um caso simulado não comprova entrega externa, nem uma validação documental confirma funcionamento do software.

### 07 — Operação e Sustentação

Na sustentação, o bloco precisa tornar observáveis as revisões de reserva, falhas de provedores, tempos de operação e atrasos de jobs sem expor dados pessoais ou segredos. Cada release deve ter versão, digest, compatibilidade, migração e evidência de teste. Uma falha de comunicação não desfaz uma reserva. A reconciliação de operações incertas e a recuperação de workers preservam idempotência e autoridade; o As-Built registra o comportamento comprovado.

## Volume 01 — resource

### 01 — Negócio e Produto

Resource identifica os profissionais ou ativos exclusivos habilitados para atender serviços. O gestor vincula a referência de um profissional ou recurso a um conjunto de serviços e atributos agendáveis. O operador usa essas referências ao selecionar quem atenderá a solicitação. O módulo não cadastra novamente a pessoa nem reserva seu horário: ele informa se o recurso é elegível dentro do escopo.

### 02 — Arquitetura

Resource consome referências confiáveis de identidade e catálogo, recebe contexto autorizado do Block Shell e fornece elegibilidade a Availability, Configuration e Booking. O cadastro de origem continua sendo a autoridade da identidade ou do serviço. A disponibilidade temporal e a ocupação são decisões de outros módulos; uma referência válida não autoriza uma reserva.

### 03 — Engenharia

ResourceService e ResourceRepositoryPort separam regras de elegibilidade da persistência. A entrada contém a referência de recurso, o serviço e o contexto; a validação impede vínculos externos inválidos ou fora do escopo. A saída é a referência elegível ou uma falha explícita. O repositório mantém os vínculos e revisões, não uma cópia do cadastro externo. As assinaturas e schemas permanecem candidatos.

### 04 — Design

ResourceSelector permite escolher um recurso entre opções elegíveis, enquanto ResourceEditor altera vínculos e atributos agendáveis. A seleção de serviço alimenta a consulta; mudança de profissional exige reavaliar o horário. A interface exibe vazio, indisponibilidade e validação distintamente e encaminha alterações ao processamento. Os controles são reutilizados na agenda, na nova reserva e no wizard.

### 05 — Gerenciamento

A entrega concentra-se na formalização de fronteira, implementação em memória e verificação da interface em 1.3.1, seguida pela integração com Availability e Configuration. Persistência SQL e regressão dependem das metas posteriores. O Volume 10 relaciona as tarefas a seus impactos sem transformar toda dependência em propriedade do módulo.

### 06 — Qualidade

Os testes verificam que referências válidas são aceitas, que recursos fora do escopo não são expostos e que um vínculo inválido não gera publicação parcial. O seletor precisa permanecer compreensível por teclado e texto. A falha do provedor externo deve ser observável sem ser confundida com uma lista legitimamente vazia.

### 07 — Operação e Sustentação

A sustentação acompanha falhas de referência, alterações de elegibilidade, revisões e disponibilidade dos provedores. Uma correção no recurso pode afetar consultas e configurações; por isso exige revisão de consumidores e regressão. Não alterar silenciosamente reservas históricas ao mudar um vínculo.

## Volume 02 — availability

### 01 — Negócio e Produto

Availability determina quando um recurso pode receber um serviço. O gestor define horários e bloqueios; o operador consulta uma janela para identificar intervalos candidatos. A consulta combina duração, preparação, regras vigentes e ocupação existente. O resultado é uma possibilidade de reserva, não a garantia de que o horário permanecerá livre.

### 02 — Arquitetura

O módulo possui as regras de disponibilidade e exceções, mas lê a ocupação por uma porta de Booking. Resource fornece recursos elegíveis, Policy fornece decisões, e Configuration organiza as regras publicadas. Booking e Waitlist consomem os intervalos. O relógio e a zona explícita permitem interpretar datas sem depender da hora local do servidor.

### 03 — Engenharia

AvailabilityService calcula intervalos para serviço, recurso e janela autorizados; AvailabilityRepositoryPort guarda regras e bloqueios conforme o modelo aprovado. O contrato de consulta CTR-001 retorna intervalos autorizados ou falha de dependência. Intervalos semiabertos permitem adjacência. A exclusão definitiva de sobreposição pertence a Booking e deve ser revalidada no commit.

### 04 — Design

AvailabilityGrid mostra horários livres, bloqueados, ocupados ou desatualizados. AvailabilityRulesEditor e BlockEditor permitem configurar vigência, zona e bloqueios; os estados de validação explicam conflitos. A seleção de horário passa uma referência de intervalo à reserva. O usuário não deve inferir confirmação pela aparência de um slot livre.

### 05 — Gerenciamento

O trabalho depende de Resource e das regras de Policy/Configuration. O pacote 1.3.2 formaliza, implementa e verifica o cálculo antes da construção de Booking. A persistência e as migrações são tratadas em G03; a integração com fila e recuperação de intervalos é verificada em G05.

### 06 — Qualidade

Verificar horário limite, adjacência, bloqueio, duração, zona e casos ambíguos ou inexistentes. O cenário de consulta concorrente não permite que duas reservas se tornem válidas só porque ambos os usuários viram o mesmo intervalo livre. A falha de catálogo ou regra deve ser explícita, sem retornar disponibilidade falsa.

### 07 — Operação e Sustentação

Monitorar latência de consultas, regras desatualizadas, erros de zona e falhas de provedores. A atualização de disponibilidade precisa respeitar reservas já existentes; bloquear incompatibilidades em vez de apagar ocupação. A análise de incidente distingue cálculo de janela e falha do comando de reserva.

## Volume 03 — booking

### 01 — Negócio e Produto

Booking é a autoridade da ocupação. Ao selecionar consumidor, serviço, profissional e horário, o operador envia uma intenção de reservar. O módulo valida o escopo e as regras e só cria uma reserva se o intervalo ainda estiver livre. Cancelamento e reagendamento são comandos autorizados; se o reagendamento falhar, a reserva original permanece. A agenda pode exibir vários profissionais, cada um com seu recurso e disponibilidade.

### 02 — Arquitetura

Booking consulta Resource, Availability, Policy, CRM e catálogo por portas e recebe do Block Shell o contexto de operação. O módulo mantém reserva, revisão e histórico; Confirmation, Attendance, Reminder e Waitlist consomem fatos de reserva sem assumir sua autoridade. Nas operações conjuntas, a mesma UoW preserva consistência entre ocupação, classificação e aceite.

### 03 — Engenharia

O comando CTR-002 recebe customerId, serviceId, resourceId, startInstant e idempotencyKey; o servidor deriva o fim do intervalo conforme duração e política. BookingService organiza casos de uso e BookingRepositoryPort persiste sob revisão. Uma transação grava a reserva, histórico, resultado idempotente e outbox, quando aplicável. A resposta inclui bookingId, estado, instantes e revisão. Em UNKNOWN, repetir ou reconciliar a mesma chave, nunca criar outra intenção automática.

### 04 — Design

A Nova Reserva compõe BookingPartyFields, ResourceSelector e AvailabilityGrid. O botão E009 envia a intenção ao contrato CTR-002 e E010 fecha a edição sem cancelar reserva existente. E011 apresenta conflito, erro, UNKNOWN ou sucesso confirmado. Agenda, BookingCard e BookingDetails projetam a situação vigente; os diálogos de reagendamento e cancelamento revalidam revisão. Estado visual não substitui autorização.

### 05 — Gerenciamento

A formalização de contrato e invariantes em 1.3.4 depende de Resource, Availability e Configuration. O incremento essencial expõe APIs e interface em 1.3.5. A prova SQL de exclusividade, UoW e idempotência em G03 é pré-requisito para a evolução de comparecimento e encaixe. O Volume 10 mantém as dependências e os critérios de gate originais.

### 06 — Qualidade

Os testes críticos disputam o mesmo intervalo, repetem chaves, simulam perda de resposta e tentam reagendamento para horário ocupado. Só um efeito pode vencer; a mesma chave e fingerprint retornam resultado consistente, e falha mantém o original. Testar autorização, revisão obsoleta, histórico, regressão de UI e efeito conjunto com Attendance/Waitlist.

### 07 — Operação e Sustentação

Monitorar conflitos, tempo de commit, erros de transação e outbox. A operação incerta precisa ser reconciliada com evidência persistida; o operador não pode receber sucesso falso. Mudanças em constraints, migrações ou contratos exigem prova de compatibilidade e recuperação, com histórico preservado.

## Volume 04 — policy

### 01 — Negócio e Produto

Policy avalia se uma ação é permitida pelas regras de negócio vigentes. Recebe o contexto da operação, a política publicada e os dados pertinentes à ação. O resultado orienta Booking, Availability, Attendance ou Waitlist, mas não grava reservas. A decisão de negócio é diferente da autorização de acesso, que permanece no host.

### 02 — Arquitetura

Configuration publica versões de política; Policy avalia o snapshot aplicável por escopo. O Block Shell entrega contexto, relógio e referências de revisão. Consumidores solicitam decisões por portas, sem copiar a política como nova autoridade. Uma política ausente, inválida ou indeterminada não concede liberação.

### 03 — Engenharia

As regras devem produzir decisões explícitas e razões, preservando a versão avaliada. Os parâmetros de cancelamento, tolerância, confirmação e encaixe são candidatos até aprovação de precedência e limites. O processamento não deve modificar ocupação nem persistir uma cópia concorrente das regras publicadas.

### 04 — Design

Policy não possui biblioteca visual direta no recorte inicial. Os formulários de Configuration permitem editar os parâmetros e outras interfaces exibem razões de elegibilidade ou rejeição. As decisões chegam como resultado de processamento; a interface não reimplementa a política como autoridade.

### 05 — Gerenciamento

O pacote 1.3.3 inicia contratos e regras em conjunto com Configuration. A publicação e verificação do wizard antecedem Booking. As políticas de confirmação e otimização são ampliadas em G04 e G05, sem fixar valores pendentes apenas para cumprir cronograma.

### 06 — Qualidade

Verificar fronteiras temporais, revisão, regras desativadas, proteção e negativa de elegibilidade. Testar que silêncio, expiração ou falha de entrega não liberam reserva sem as condições previstas. A configuração inválida deve falhar sem publicação parcial.

### 07 — Operação e Sustentação

Registrar a versão e razão de decisão, sem expor informação desnecessária. Mudanças de política exigem invalidar snapshots e reavaliar operações quando aplicável; não reescrever silenciosamente reservas anteriores. Diagnosticar diferenças entre negativa de negócio e negativa de autorização.

## Volume 05 — configuration

### 01 — Negócio e Produto

Configuration oferece ao gestor um fluxo de preparação das regras de agendamento. Ele seleciona contexto, recursos, horários e políticas, revisa o rascunho e publica uma versão válida. Enquanto estiver em edição, o rascunho não modifica a operação corrente. A publicação constitui uma mudança explícita, não uma sequência de ajustes parciais.

### 02 — Arquitetura

Configuration detém o rascunho e as revisões publicadas; consulta referências de Resource e Availability e fornece snapshots a Policy e demais consumidores. A autorização do gestor e o escopo vêm do host. A publicação deve ter uma fronteira consistente e invalidar metadados afetados após commit.

### 03 — Engenharia

O wizard transporta rascunho, escopo, versão esperada e parâmetros; os contratos CTR-006 e CTR-012 tratam políticas específicas. A coordenação de publicação global requer reconciliação do contrato, sem supor atomicidade entre duas chamadas isoladas. A validação preserva a versão anterior se houver conflito, falha ou dados inválidos.

### 04 — Design

ConfigurationWizard organiza etapas, salvamento e retomada; PolicySettingsForm edita parâmetros e PublishConfigurationDialog apresenta revisão e confirma publicação. Avançar ou aplicar ao rascunho não equivale a publicar. Os campos dependentes de política devem indicar erro e impedir envio inválido sem perder os valores informados.

### 05 — Gerenciamento

A entrega inicial de Configuration compartilha o pacote 1.3.3 com Policy e depende de Resource. A composição de jornadas essenciais ocorre em 1.3.5. As novas políticas e respectivas verificações entram nos incrementos G04 e G05, preservando o versionamento de configuração.

### 06 — Qualidade

Verificar rascunho interrompido, retomada, versão obsoleta, escopo indevido e bloqueio incompatível com reserva. Uma publicação parcial ou aprovação implícita viola a fronteira do módulo. A interface deve explicar conflitos e manter a versão publicada quando a ação falhar.

### 07 — Operação e Sustentação

Manter rastreio de revisão publicada, erros de validação e invalidação de cache. Uma alteração de política precisa de revisão, autorização e compatibilidade; não aplicar retroativamente de modo silencioso. Em incidente, distinguir rascunho não publicado de configuração efetivamente vigente.

## Volume 06 — reminder

### 01 — Negócio e Produto

Reminder programa lembretes conforme a política vigente, a reserva atual e os momentos de envio autorizados. Quando o horário de despacho chega, o worker revalida se a solicitação ainda é pertinente. O módulo não interpreta silêncio como cancelamento e não modifica a ocupação por falha de comunicação.

### 02 — Arquitetura

Reminder consome mudanças de Booking, políticas e revisão do contexto. Utiliza relógio, scheduler, persistência de dispatch e porta de notificação FO-01. A entrega é efeito externo, separado da transação de reserva. Workers têm identidade de serviço e escopo revalidado, sem reutilizar a sessão do operador.

### 03 — Engenharia

Cada despacho tem chave lógica que identifica reserva, revisão e regra programada. O processamento planeja, reivindica e revalida o job antes do envio, registra tentativas e reconcilia resultado incerto. Reagendamentos e cancelamentos invalidam trabalho obsoleto; a seleção do adapter, lease e retenção depende de especificação final.

### 04 — Design

Reminder não possui interface própria neste recorte. Estados de entrega são projetados nas interfaces de Confirmation e Booking, e parâmetros de envio são definidos pela configuração. A apresentação precisa distinguir pendência, falha e intenção do consumidor, sem transformar o estado do canal em estado de reserva.

### 05 — Gerenciamento

O pacote 1.5.1 formaliza a fronteira temporal, implementa programação e dispatch e verifica os perfis após G03. Confirmation depende dessas interfaces para integrar solicitação e entrega. A integração de API e persistência do incremento ocorre em 1.5.4.

### 06 — Qualidade

Verificar janela de envio, supressão de job obsoleto, callbacks duplicados, falha de provedor e UNKNOWN. Repetir efeitos deve respeitar a chave lógica e a revisão, sem criar novos despachos indevidos. O laboratório prova semântica, mas somente o provedor real comprova entrega.

### 07 — Operação e Sustentação

Acompanhar atraso, fila, tentativas, leases e falhas de canal. Reconciliação deve consultar ou repetir com identidade e chave corretas; jobs vencidos são suprimidos. O operador precisa visualizar falha sem que a reserva seja cancelada automaticamente.

## Volume 07 — confirmation

### 01 — Negócio e Produto

Confirmation representa a intenção de comparecer a uma reserva em determinada revisão. Uma solicitação pode ser enviada antes do atendimento e o consumidor responde dentro da janela permitida. A intenção registrada não se confunde com entrega, presença ou cancelamento; ausência de resposta mantém a reserva até comando ou regra autorizada.

### 02 — Arquitetura

Confirmation recebe eventos de Booking e resultados de Reminder e integra o canal através de contrato. A autoridade da intenção pertence a este módulo, enquanto Booking continua dono da ocupação e Attendance da presença. Callbacks exigem identidade, correlação e escopo verificados; revisão antiga não pode afetar a reserva atual.

### 03 — Engenharia

ConfirmationRequest e ConfirmationResponse representam solicitação e evidência da resposta. O contrato CTR-007 registra intenção com requestId, revisão e referência externa de evento, deduplicada. Expiração e recusa são estados distintos; alterações de reserva invalidam solicitações anteriores. O comando de cancelamento pertence a Booking, não ao callback por si só.

### 04 — Design

ConfirmationBadge apresenta intenção e entrega separadamente. ConfirmationPanel lista solicitações no escopo autorizado e permite reconciliação conforme binding a definir. A tela não deve indicar presença ou cancelamento a partir de uma mensagem entregue. O operador precisa identificar revisão, expiração e falha de forma textual.

### 05 — Gerenciamento

O pacote 1.5.2 formaliza solicitação e resposta, implementa o ciclo e integra Reminder e Booking. Sua verificação antecede a homologação de Attendance no incremento G04. A entrega depende de canais simulados no lab e de contratos reais reconciliados em G07.

### 06 — Qualidade

Testar deduplicação, resposta tardia, revisão obsoleta, silêncio, expiração, falha de envio e identidade inválida. Um evento repetido produz no máximo um efeito válido. Uma resposta legítima não pode alterar presença ou liberar ocupação por conta própria.

### 07 — Operação e Sustentação

A operação acompanha atraso de solicitação, falha de entrega, revisão obsoleta e respostas rejeitadas. Evidência append-only e correlação permitem investigar divergências. Preservar a intenção atual e evitar reprocessar eventos antigos como novos.

## Volume 08 — attendance

### 01 — Negócio e Produto

Attendance registra o comparecimento real, separado da intenção previamente informada. Um operador autorizado registra a chegada; depois, conforme política e tolerância, a presença ou ausência é classificada. Correções são auditáveis. A classificação não permite restaurar um horário já liberado e ocupado por outra reserva.

### 02 — Arquitetura

O módulo detém AttendanceRecord e histórico por revisão. Consulta Booking e Policy através das portas injetadas e fornece classificação a Waitlist e às projeções. As ações de chegada e liberação precisam ser serializadas quando disputam o mesmo recurso. A identidade do ator vem do host, não do formulário.

### 03 — Engenharia

CTR-008 registra check-in com reserva, revisão e chave; CTR-009 classifica e registra razão quando aplicável. O processamento verifica estado, tempo e autorização, persistindo a classificação única por revisão e histórico. Consulta CTR-010 retorna projeção autorizada. O instante efetivo da chegada é estabelecido pelo servidor.

### 04 — Design

AttendanceBadge comunica aguardando, presente ou ausente. CheckInAction envia a ação e apresenta o resultado confirmado; AttendancePanel permite classificação e correção conforme regra. BookingLookup auxilia a localizar a reserva autorizada. Estados não classificados, UNKNOWN e falhas devem permanecer explícitos.

### 05 — Gerenciamento

O pacote 1.5.3 formaliza contratos, implementa chegada, classificação e consulta, e verifica em conjunto com Confirmation. A integração 1.5.4 amplia persistência e APIs. As disputas com liberação e encaixe são novamente verificadas em G05.

### 06 — Qualidade

Testar chegada antes e depois da tolerância, duplicidade, correção auditada e corrida com classificação ou liberação. Presença e ausência não podem coexistir como classificação efetiva na mesma revisão. Negar ator ou tenant indevidos e não recuperar ocupação já liberada por chegada tardia.

### 07 — Operação e Sustentação

Monitorar tentativas duplicadas, conflito de revisão e classificação pendente. Reconciliação de UNKNOWN não repete chegada como nova operação. Correções preservam histórico e autoria; incidentes envolvendo liberação exigem analisar Booking e Waitlist conjuntamente.

## Volume 09 — waitlist

### 01 — Negócio e Produto

Waitlist coordena interesses de consumidores em horários que possam se tornar disponíveis. Uma reserva sujeita a encaixe continua ocupando o intervalo até liberação autorizada conforme política. Após a liberação, o módulo calcula a janela residual, seleciona candidatos elegíveis e oferece um horário. Uma oferta não ocupa o recurso; somente o aceite confirmado em Booking cria nova reserva.

### 02 — Arquitetura

O módulo detém WaitlistEntry e SlotOffer e coordena Booking, Attendance, Availability, Resource e Policy. A ocupação e a classificação preservam seus proprietários. A liberação e o aceite exigem a unidade de trabalho conjunta prevista; canal e scheduler são portas externas com autorização e revisão.

### 03 — Engenharia

CTR-013 libera apenas quando as condições de elegibilidade, tempo, aviso e proteção estão satisfeitas. CTR-014 administra interesse; CTR-015 seleciona candidatos; CTR-016 emite oferta e CTR-017 processa resposta. A janela residual inclui duração e buffers. No aceite, CTR-002 cria a reserva e a oferta/entrada muda de estado após commit conjunto; concorrência admite no máximo uma ocupação.

### 04 — Design

WaitlistPanel apresenta interesses, janela e candidatos; SlotEligibilityBadge diferencia protegida e sujeita a encaixe. ReleaseSlotDialog confirma liberação autorizada e SlotOfferDialog diferencia aceite, recusa e fechamento local. O indicador de ocupação recuperada deriva de reservas efetivas, não de ofertas emitidas.

### 05 — Gerenciamento

G05 formaliza liberação em 1.6.1, fila em 1.6.2, oferta e aceite em 1.6.3 e integra persistência, UI e indicadores em 1.6.4. As provas de G04 e do Booking SQL são pré-requisitos. A ordem evita desenvolver oferta antes de garantir que liberação e ocupação sejam consistentes.

### 06 — Qualidade

Verificar falta de aviso, proteção, chegada concorrente, janela residual insuficiente, prioridade, expiração, duplicidade de aceite e disputa com reserva comum. Nenhuma oferta bloqueia intervalo por si só. A perda de resposta deve reconciliar pela mesma chave; os indicadores contam apenas efeitos confirmados.

### 07 — Operação e Sustentação

Monitorar liberação, ofertas expiradas, fila, atraso de worker e tempo efetivamente recuperado. Corrigir concorrência ou política exige regressão conjunta com Booking e Attendance. Uma chegada tardia recebe alternativas autorizadas, sem reocupar automaticamente intervalo já utilizado.
