# Syndes Infrastructure — arquitetura e provimento v0.1

04/12/2026 | As-Designed candidato; direção acordada na retomada do FO-06. Não é inventário de infraestrutura instalada nem autorização de provisionamento. Complementa EB-005/006 e V00-STD-003. Não cria setor, bloco, serviço ou pacote adicional, nem altera os 107 blocos.

## Autoridade e escopo

O módulo declara demanda independente de host; a infraestrutura declara capacidade, provedor, binding por ambiente, evidência e lacunas. A matriz referencia IDs de demanda, portas e requisitos existentes; não copia contratos funcionais. CORE é provedor lógico, não necessariamente infraestrutura física; IAM, CRM, catálogo e canais conservam ownership. Esta pasta é a vista integrada de infraestrutura, não substitui manifests reais em infra/, ADRs, catálogo de ownership ou runbooks. deployment/ continua responsável pelas escolhas de implantação; referenciar esses registros, não duplicá-los. Repositório público: não publicar DSN, credenciais, IPs internos sensíveis, regras privadas ou dados pessoais.

## Sete áreas

| Área | Conteúdo e entregável |
|---|---|
| V01 Negócio | criticidade, continuidade, custo, impacto de indisponibilidade e SLO negociado |
| V02 Arquitetura | topologia lógica, zonas de confiança, segmentação, fluxos e dependências, topologias físicas por ambiente |
| V03 Engenharia | runtime, hosts, containers, rede, dados, IAM, secrets, manifestos e configurações versionadas |
| V04 Design | diagramas de implantação, comunicação, confiança, dependências e recuperação |
| V05 Gerenciamento | provisionamento, capacidade, responsáveis, metas, gates e custos |
| V06 Qualidade | isolamento, carga, resiliência, segurança, restauração e evidências |
| V07 Operação | monitoramento, alertas, incidentes, backups, restore, escala, releases, rollback e As-Built |

## Catálogo de capacidades candidatas (autoridade dos IDs INF-CAP)

| ID | Capacidade | Provedor candidato | Área de ownership a reconciliar | Contrato de serviço |
|---|---|---|---|---|
| INF-CAP-COMPUTE | Computação e runtime | Core Host / Workspace frontend; containers conforme composição | Tecnologia | Capacidade e perfil de execução; readiness, drenagem e limites |
| INF-CAP-NETWORK | Rede e conectividade | Proxy, DNS, TLS, firewall e redes privadas | Tecnologia | Fluxos permitidos, isolamento, limites de tempo, egress autorizado |
| INF-CAP-DATA | Persistência e isolamento | PostgreSQL por tenant via host | Tecnologia | Durabilidade, isolamento, transação, backup; Control Plane separado |
| INF-CAP-IDENTITY | Identidade e contexto | Core Host / IAM; Keycloak como candidato de binding | CORE/Tecnologia | Identidade autenticada e contexto confiável; nenhuma concessão automática |
| INF-CAP-AUTHZ | Autorização e entitlement | Core / Control Plane / OpenFGA como candidato de binding | CORE/Tecnologia | Escopo, ação e recurso; perfil instalado, ENABLED e autorização distintos |
| INF-CAP-EVENTS | Entrega de eventos | Outbox tenant / plataforma de eventos existente | CORE/Tecnologia | Entrega ao menos uma vez, deduplicação, replay; commit local atômico quando exigido |
| INF-CAP-JOBS | Jobs e execução temporal | Scheduler/worker via host, implementação pendente | CORE/Tecnologia | Identidade de serviço, lease/fencing, atraso, retomada e supressão de vencidos |
| INF-CAP-TIME | Relógio confiável | Clock do host e sincronização temporal | Tecnologia | Instantes UTC, zona IANA, precisão e deriva a validar |
| INF-CAP-CACHE | Cache e invalidação | Metadados versionados no host; serviço externo não obrigatório | CORE/Tecnologia | Chave segmentada, revisão, invalidação e TTL a aprovar |
| INF-CAP-OBS | Observabilidade | Logger/métricas/traces do host; pipeline candidato | Tecnologia | Correlação, diagnóstico, proteção de dados e alertas |
| INF-CAP-SECRETS | Segredos e certificados | Secret store / certificados; OpenBao como candidato de binding | Tecnologia | Referências a segredos, rotação, menor privilégio; nunca credencial no repo |
| INF-CAP-DEPLOY | Deployment e configuração | GitHub Actions, artefato fixado e hospedagem gerenciada a decidir | Tecnologia | Perfis, versões, migrações, promoção, rollback compatível |
| INF-CAP-RECOVERY | Continuidade e recuperação | Backups, restauração e runbooks de plataforma | Tecnologia | RPO/RTO aprovados, restore testado, replay e reconciliação |

Nenhum binding homologado nesta revisão. A indicação de provedor não cria componente adicional. Reusar infraestrutura existente e consultar AGENTS.md, catalog/work-units.json, infra/, docs/engineering/ADR-COMPOSICAO-MODULAR-CORE-20261111.md e ADR-PLATFORM-EVENTS-20261111.md antes de implementação. Os nomes de ownership acima são áreas candidatas, não IDs de work units aprovados.

## Oito domínios de infraestrutura

Computação: runtime, host, containers, CPU/RAM/IO; rede: ingress/egress, DNS/TLS, segmentação e firewall; persistência: banco tenant, Control Plane separado, cache, storage, réplicas quando justificadas; segurança: IAM, autorização, secrets e certificados; observabilidade: logs/métricas/traces/alertas; deployment: CI/CD, ambientes, releases, migrações e rollback; continuidade: backup/restore, recuperação, reconciliação; capacidade: dimensionamento, picos, custo e escala. Cada domínio atravessa as sete áreas. Não duplicar controles transversais.

## Matriz de demanda e provimento

Fonte piloto: [DEMANDAS-INFRA-FO-06-v0.5.json](../../blocks/FO-06/DEMANDAS-INFRA-FO-06-v0.5.json). O mesmo ID INF-CAP é usado pelos consumidores. Por ambiente, binding deve identificar capabilityId, demandIds ou seleção explícita, providerRef, ownerRef, versão, perfil, limites, dependências, local de configuração, evidência e estado. Estados distintos: demanda candidata/aprovada; binding pendente/candidato/verificado; implantação e operação comprovadas separadamente. Sem métrica inventada, registrar pendência com critério de fechamento. Provedor aprovado não implica binding verificado para todos os consumidores.

```mermaid
flowchart LR
  M["Módulos: demanda INF"] --> D["Registro de demanda + portas"]
  D --> C["Catálogo de capacidades INF-CAP"]
  C --> B["Binding por ambiente"]
  B --> E["Manifesto / evidências / As-Built"]
```

## Perfis e topologia

LAB: adapters controlados, dados sintéticos e sem mensagens reais; integração real não comprovada. STAGING: adapters reais ou sandbox conforme gate, identidade e dados segregados, validação de carga e restore. PROD: apenas composição autorizada, secrets gerenciados, backups testados, autorização real e artefato homologado. O módulo não fixa host, container ou região; o provisionamento define localização após demanda. Não assumir que monólito modular exige um serviço por módulo. Topologia física, hosts, rede, quotas, custos, SLO, RTO/RPO, versão e provedores concretos permanecem pendentes; não publicar valores sem medição ou aprovação.

## Próximos critérios de fechamento

Reconciliar capacidades com inventário real e ADRs; identificar demandas obrigatórias/condicionais e incompatibilidades por ambiente; estimar capacidade por carga medida (picos, concorrência, I/O, retenção e margem); definir topologia mínima para MVP e evolução por gatilhos; registrar evidências de segurança, restore e disponibilidade. Consolidar demandas progressivamente conforme blocos entrarem em engenharia, sem aguardar todos os 107 nem construir toda a infraestrutura antecipadamente. Sem alteração de G00–G07 ou autorização de deploy.

## Glossário
INF: infraestrutura; IAM: gestão de identidade e acesso; SLO: objetivo de nível de serviço; RPO: perda de dados tolerável; RTO: tempo de recuperação tolerável; TLS: proteção de transporte; CI/CD: integração e entrega contínuas; binding: associação concreta de capacidade a provedor/ambiente; As-Built: estado real comprovado.
