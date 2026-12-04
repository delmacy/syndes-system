# FO-06 — Central de Agendamento

**Revisão documental atual: v0.4.0 (30/11/2026).** Escopo autorizado; detalhamento e homologação pendentes.

## Ordem de leitura e precedência

- [Revisão v0.4](Syndes_FO-06_Revisao_Encaixes_Testes_v0.4.md): encaixes condicionais, fila de interessados, contexto arquitetural e laboratório isolado.
- [Revisão v0.3](Syndes_FO-06_Revisao_Confirmacao_Checkin_v0.3.md): confirmação antecipada, check-in e comparecimento.
- [Exemplo parcial da biblioteca](../../standard/examples/FO-06.json): exemplo de formalização anterior, não baseline completa; aplicar precedência das revisões.

As revisões complementam a especificação-base v0.2 produzida na conversa. O PDF consolidado v0.4 foi disponibilizado separadamente. Os arquivos Markdown aqui preservam as revisões v0.3 e v0.4; não constituem a importação integral do texto-base v0.2 ou do PDF. Nenhum workflow ou código de aplicação foi alterado.

## Diretriz de testes

Implementar a lógica de FO-06 de verdade. Simular dependências por portas e adaptadores de laboratório: IAM/contexto, repositórios e unidade de trabalho em memória, CRM, catálogo, canal, clock, scheduler/outbox e telemetria. Distinguir evidências dos níveis L0–L3 das de L4–L5. Nenhuma conclusão sobre concorrência SQL, durabilidade, segurança real ou entrega externa decorre de mocks. Não permitir adaptadores de identidade de teste em produção.

## Referências de engenharia

- [V00-STD-002](../../standard/V00-STD-002.md) e seus modelos.
- V00-STD-001 v0.1, 72 critérios, 12 volumes e Stage Assembly v0.6 preservados.
- Novos requisitos, contratos, classes e testes permanecem especificações; nenhum teste de runtime foi executado.

Conflitos entre esta baseline e documentos antigos exigem reconciliação explícita.

## Revisão transversal v0.5 — 04/12/2026

- [Componentização dos sete volumes e implementação técnica](COMPONENTIZACAO-TRANSVERSAL-FO-06-v0.5.md).
- [Inventário modular candidato](MODULAR-REGISTRY-v0.5.json).
- [V00-STD-003](../../standard/V00-STD-003.md).

Esta revisão complementa v0.4. A fonte oficial é o repositório; PDF exclusivamente derivado. A consolidação integral está bloqueada pela importação/reconciliação do texto-base e fontes ainda ausentes. Não confundir inventário candidato com código ou release. G00 permanece pendente.
