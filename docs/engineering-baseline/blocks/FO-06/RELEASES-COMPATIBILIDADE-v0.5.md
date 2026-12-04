# FO-06 — Controle de configuração, versões e distribuição v0.5

As-Designed candidato. Aplica V00-STD-003, CFG-SYNDES-001, ADR-COMPOSICAO-MODULAR-CORE-20261111 e AGENTS.md. Não autoriza publicação, deploy, G00 ou alteração do SQL 002. Não substitui o pipeline mainline.

## 1. Unidades independentes e fronteiras

- 20 pacotes candidatos no registro IMPLEMENTACAO-PACOTES, com nomes e exports públicos. Frontend é biblioteca estática do Workspace React/Vite, não microfrontend, processo independente ou plugin remoto.
- O repositório atualmente usa npm, dependências locais file: e pacotes private:true; preservar enquanto não existir ADR de distribuição aprovado. O namespace @syndes consta nos manifests existentes, mas isso não comprova titularidade externa.
- Opção recomendada para decisão: manter build local e empacotar tarballs npm internos com versões exatas, checksum e lockfile. Depois validar GitHub Packages privado sob namespace efetivamente autorizado (pode exigir outro scope). Nunca publicar publicamente por padrão. Para publicação privada, verificar registry, acesso de instalação, política de tokens, licença, privacidade, retenção, quotas e recuperação. Nenhum segredo no git.
- Separar release de pacote, release de composição do FO-06, release de aplicação (Core Host/Workspace) e implantação por perfil/tenant. Uma correção de UI pode mudar somente seu pacote de domínio, porém requer rebuild do consumidor e, se manifesto fixar versão exata, nova composição do bloco. Backend não precisa mudar se contrato compatível. Entitlement por tenant não instala pacote dinamicamente.

## 2. SemVer e testes de compatibilidade

| Mudança | Versão mínima candidata | Validação |
|---|---|---|
| Refatoração interna sem efeito público | patch | testes do proprietário e consumidores afetados |
| Correção compatível de comportamento | patch | regressão do bug e contrato |
| Campo de resposta adicional realmente opcional | minor | consumidor antigo e novo; leitores estritos podem exigir nova versão |
| Nova ação/rota/prop opcional | minor | contratos e UI antiga/nova |
| Remoção/renomeação de campo obrigatório, operação ou prop | major | nova versão de contrato e migração de consumidores |
| Alteração de significado, erro, autorização, garantia transacional ou idempotência | major se incompatível | segurança, estado, concorrência e migração |
| Evento novo | minor se consumidores antigos toleram | replay e consumidores antigos |
| Evento existente incompatível | major/nova versão de evento | coexistência ou conversor explícito, sem downgrade implícito |
| Migração física de tabela | não deduzir SemVer só pelo DDL | compatibilidade aplicação antiga/nova, plano de expansão/contração e restauração |

O SemVer do pacote e a versão do contrato público são distintos. Uma correção de implementação não modifica CTR v1 se preservar seu significado. Compatibilidade não é inferida por string de versão: evidência de testes de contratos é obrigatória.

## 3. Matriz de relação provedor/consumidor

| Provedor | Consumidor | Compatibilidade requerida |
|---|---|---|
| fo06-contracts | todos os servidores, SDK e UI | schemas, erros, tipos, eventos e versões; nunca importar runtime servidor |
| fo06-client | 7 UIs de módulo e composição UI | transporte injetado, erros e UNKNOWN, autenticação fornecida pelo host, compatibilidade do DTO |
| servidor de domínio | composição server, Core Host | exports, porta, ordem de registro, invariantes, contexto e UoW |
| UI de domínio | composição UI, Workspace | props, eventos, slots, estados, acessibilidade e regressão visual |
| front-shared | UIs de módulo e composição | tokens/props públicos, temas, teclado, contraste; sem regras de domínio |
| CORE/IAM, FO-02/05, FO-01 | servidores FO-06 | contrato e perfil exatos; testes contra fake e provedor real em gates separados |
| Booking/Attendance/Waitlist | operação atômica compartilhada | mesma fronteira de transação, revisão e resultado idempotente; revalidar compatibilidade conjuntamente |

Testes candidatos adicionais sem renumerar os 36 históricos: check de exports e importações proibidas; comparação schema anterior/atual; consumidores antigos × provedor novo e consumidor novo × provedor antigo quando suportado; build de pacote instalado (não só import local); replay de evento e migration/restart; regressão visual por consumidor. Se uma combinação não for suportada, impedir composição antes da inicialização; não prometer compatibilidade universal.

## 4. Manifesto obrigatório de composição

Arquivo imutável de release com blockId, blockVersion, sourceCommit, todos os packageIds e versões exatas, hashes de pacote, lockfile hash, perfis permitidos, versões de contrato e schema, migrações por proprietário, builds/digests do Host e Workspace, evidências CI e gate, aprovação e limitações. Valor ausente = não publicado/não homologado. Lockfile deve resolver referências imutáveis e registro verificável, não latest. O artefato de homologação deve ser o mesmo promovido para operação, quando suportado.

## 5. Sequência de release e rollback

1. Identificar mudança e impacto pelos vínculos do registro; selecionar SemVer e versão de contrato.
2. PR curto; validar fontes, build/testes isolados, contrato e consumidores. Não aprovar a si próprio alterando testes para legitimar desvio.
3. Preparar artefatos com dependências fixas, inspeção de conteúdo e evidências; publicar apenas no registry aprovado. Registrar versão, hash e proveniência. Não usar mesma versão para conteúdo diferente.
4. Atualizar manifesto da composição, executar testes integrados e obter gate apropriado. G06 comprova laboratório; G07 integração real. Sem autorização de deploy a partir da mera publicação.
5. Implantar somente perfil homologado, com backup, migração testada, smoke, monitoramento e rollback/forward fix. A autoridade de dados e a versão de schema precisam permanecer compatíveis.
6. Incidente: identificar composição/versão/pacote/componente/CTR/CLS/TST e escopo; avaliar regressão; nunca reverter aplicação para schema incompatível. Retirar versão defeituosa da seleção sem apagar evidência. Versão já publicada permanece rastreável.

## 6. Especificação da primeira prova de distribuição (sem execução)

Aproveitar tasks 1.2.1-02/03, 1.2.4-01, 1.7.3-01/02/03 e critérios G01/G06. Produzir um tarball candidato de contrato e um consumidor isolado; validar conteúdo, exports, dependências, checksum e instalação offline ou registry de teste sem dados reais. Verificar que pacote UI não incorpora servidor, e composição rejeita versão incompatível. Só replicar após ADR e aprovação da prova. Nenhum release declarado.

## 7. Glossário

SemVer: versão semântica major.minor.patch. SDK: biblioteca cliente. Manifesto: inventário fixo de uma composição. Digest: hash do artefato. UoW: unidade transacional de trabalho. ADR: registro de decisão arquitetural. As-Built: configuração efetivamente comprovada. UNKNOWN: resultado observado indeterminado; reconciliar pela chave original.
