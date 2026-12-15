# JCode — técnicas para contexto, contabilização e retomada

| Campo | Valor |
|---|---|
| ID | `LR-AGENT-021` |
| Nome | `1jehuang/jcode` |
| Tipo | Repositório |
| Fonte oficial | https://github.com/1jehuang/jcode |
| SHA completo | `0cc049e7e7942691b32d52e7e6a2277d0a21509f` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · checkout Git e trechos da coleta original |
| HEAD atual | INDISPONÍVEL · sem nova consulta nesta consolidação |
| Upstream conferido | 2026-12-14 · pin da inspeção original, preservado em 2026-12-15 |
| Categoria | Contexto de agentes, orçamento, persistência e telemetria |
| Projetos beneficiados | Alethe, Studio e Agent Hub |
| Licença | MIT na raiz do JCode. AgentGrep separado: ver §8 |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **ADAPT** · avaliar técnicas nas capacidades já existentes |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-15 |
| Última verificação | 2026-12-14 |
| Próxima revisão | Quando algum experimento receber autorização ou quando os termos do provedor mudarem |

## 1. Origem e escopo

A entrega original foi a resposta da investigação pontual na conversa. Ficaram preservados no Work 29 arquivos públicos selecionados, a árvore no pin, o coletor, o manifesto e o README do AgentGrep separado e as fontes de termos e telemetria. A ficha recupera as conclusões e aponta para os arquivos fixados por SHA. A comparação usa os pontos do Agent Hub, Lia Project/Alethe e Studio conferidos na rodada original. [Árvore do JCode][tree] · [Índice de transferência](../../audits/TRANSFER-INDEX-2026-12-15.md)

## 2. P0 · Cobertura de contexto no Agent Hub e nas Skills

**Observado no código.** AgentGrep extrai das respostas de ferramentas as regiões que o agente recebeu, usa histórico, recência e compactação e confere alteração de arquivos por mtime. O Hub já trabalha com contexto seletivo e envelopes de saída. A lacuna é um recibo incremental de entrega por execução, identificando arquivo, região ou símbolo e revisão ou digest estável. Usar os pontos de busca existentes e reabrir a leitura quando o conteúdo mudar ou o recibo for insuficiente. **Aceite proposto.** Replay com região repetida, arquivo alterado e compactação. Medir bytes entregues, releituras e referências obrigatórias preservadas. [Contexto][context] · [Validação de cobertura][freshness] · [AgentGrep separado][grep]

## 3. P0 · Recibos idempotentes na Alethe

**Observado no código.** O outbox grava antes do envio, repete com o mesmo ID e exige um recibo durável correspondente. Eventos com timestamp têm janela de reenvio de sete dias e ficam no disco após expirar. O servidor define retenção de oito dias para a chave do recibo. No servidor, instalação e ID formam a deduplicação, aplicada com restrição de unicidade e `ON CONFLICT DO NOTHING`. A emissão de outro evento cria outro UUID, então o mecanismo cobre reenvio do mesmo evento persistido. A captura duplicada de uma resposta do provedor continua possível. Alethe já reserva orçamento estimado e distingue estimativa de uso informado. **Aceite proposto.** Determinar a identidade na captura, preservar tentativas reais distintas e testar perda do recibo, reinício, duas entregas do mesmo evento e duas chamadas efetivas. Separar entrada, saída, leitura e criação de cache conforme a semântica do provedor, com custo estimado e cobrado em campos próprios. [Outbox][outbox] · [Emissão][emit] · [Worker][worker] · [Migração][migration]

## 4. P1 · Diagnóstico de KV cache na Alethe

**Observado no código.** O monitor compara assinaturas e uso de cache informado. A proposta é correlacionar mudanças em sistema, ferramentas e prefixo de mensagens com os contadores disponíveis no adaptador. Registrar rota efetiva, modelo e perfil, mudança de prefixo, compactação ou expiração quando houver evidência. Usar `unknown` quando telemetria ou causa estiverem indisponíveis. Digests locais bastam para o diagnóstico, com RAM do processo medida separadamente. **Aceite proposto.** Replay de cache hit, alteração do prefixo, troca de rota e ausência de contadores, com classificação distinta e sem corpo do prompt. [KV Cache Monitor][kv]

## 5. P1 · Retomada no Studio

**Observado no código.** A persistência usa journal e checkpoint, recupera estado por replay e trata a cauda truncada. O Studio já retoma no primeiro passo pendente e reconstrói o handoff a partir de metadados compactos. Reaproveitar a técnica nos recibos de efeitos, nas referências de artefatos e nas versões aprovadas. **Aceite proposto.** Queda entre gravação e confirmação, replay repetido e journal com cauda truncada preservam passos aprovados e identificam efeitos incertos para revisão. [Persistência][session]

## 6. P2 · RAM incremental e ociosidade no Studio e no Hub

**Observado no código.** Há estimativa de bytes de sessão com atualização incremental e passagem de hibernação em ociosidade. A adaptação candidata mede bytes serializados e pode liberar índices e caches derivados, com retenção do histórico. Bloquear a liberação durante turno, ferramenta, alerta ou migração. **Aceite proposto.** Medir `working set`, `private bytes` e p95 de retomada no supervisor existente no Windows, com restauração e sem perda de estado. O benefício no ambiente Lia está em aberto. [Estimativa de sessão][ram] · [Ociosidade][idle]

## 7. OAuth, roteamento, credenciais e termos

**Observado no código e na documentação.** JCode tem descoberta de credenciais após confiança explícita, PKCE/state e armazenamento local. O lock entre processos visto é Unix. A guarda identificada no Windows é por processo. Há caminhos de uso de endpoints de assinatura. O Studio já usa perfis isolados de CLIs nativos, com verificações de identidade, concessão, franquia e risco de custo. O aproveitamento proposto registra rota pedida e efetiva por perfil e método autorizado. Descoberta, importação e failover de credenciais ou assinaturas ficam como referência.

A documentação da Anthropic restringe a oferta de login Claude.ai e a gestão de credenciais por terceiros em nome de usuários, com orientação específica para login no próprio binário oficial. Os termos OpenAI ROW vedam contornar limites. As fontes são as observadas na pesquisa anterior. Antes de qualquer uso, confirmar o contrato do provedor, plano e superfície autorizada. [OAuth][oauth] · [Armazenamento][accounts] · [Failover][failover] · [Política Anthropic][anthropic] · [Termos OpenAI ROW][openai]

## 8. Telemetria e licenciamento

A documentação distingue telemetria de uso habilitada por padrão e opções separadas, desligadas por padrão, para e-mail de OAuth e transcrição completa. A recomendação Lia é manter recibos locais mínimos, sem e-mail, identificador da conta do provedor ou transcrição exportada. A licença MIT da raiz do JCode foi lida no pin. No AgentGrep separado, o manifesto declara MIT e a busca na árvore não encontrou o respectivo arquivo de licença. A recuperação é documental e aponta para as fontes. Direitos de componentes separados e termos de acesso têm verificação própria. [Telemetria][telemetry] · [Licença raiz][license] · [Manifesto AgentGrep][greplicense]

## 9. Evidências preservadas

A tabela identifica quatro arquivos retidos na coleta original por SHA-256. Os permalinks permitem recuperá-los no mesmo pin para inspeção. Nenhum arquivo fonte de produto, cópia de credencial ou resposta de provedor foi incluído na ficha.

| Arquivo no upstream | SHA-256 da cópia retida |
|---|---|
| [`agentgrep/context.rs`][context] | `17a6fe2c50878bdb252fe3ad2282a569685bf1de10e26982c3c697dae2416916` |
| [`usage_outbox.rs`][outbox] | `0178054b19691de48d68f8bdc87b3043528df2e70cb6cef6e130447f86d042f7` |
| [`kv_cache_monitor.rs`][kv] | `d374fce8d8eee3b73be415ac7afe52daa68e4010d30bfdd921ba5d6856a25b2a` |
| [`session/persistence.rs`][session] | `45e357812eb04bc9d1c4549dba10f53e6311c96c37369ccd13e389c02a87bb0a` |

## 10. Estado da transferência

Inspeção estática e comparação com o Lia. A rodada original não instalou nem executou o JCode, conectou contas ou fez chamadas pagas. Ganho de contexto, cache, RAM, latência, custo de uso e Windows permanecem sem benchmark. Tokens de pesquisa, chamadas ao modelo, modelo/esforço, duração e retrabalho têm valor `not_reported`. Começar pelos dois replays P0 se houver autorização, reaproveitando as Skills e superfícies existentes. [Índice por produto](../../audits/TRANSFER-INDEX-2026-12-15.md#3-encaminhamento-por-produto)

[tree]: https://github.com/1jehuang/jcode/tree/0cc049e7e7942691b32d52e7e6a2277d0a21509f
[context]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-app-core/src/tool/agentgrep/context.rs#L28-L155
[freshness]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-app-core/src/tool/agentgrep/context.rs#L729-L813
[grep]: https://github.com/1jehuang/agentgrep/tree/ff7ba82913f4c3a1d69062767d7661de7de80e4b
[outbox]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-telemetry-core/src/usage_outbox.rs#L1-L147
[emit]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-telemetry-core/src/lib.rs#L2250-L2318
[worker]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/telemetry-worker/src/worker.js#L2447-L2477
[migration]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/telemetry-worker/migrations/0031_usage_report_receipts.sql
[kv]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-base/src/kv_cache_monitor.rs#L574-L727
[session]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-base/src/session/persistence.rs#L57-L181
[ram]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-base/src/session.rs#L627-L745
[idle]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-app-core/src/agent/idle_hibernation.rs#L1-L53
[oauth]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/OAUTH.md
[accounts]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-base/src/auth/account_store.rs
[failover]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/crates/jcode-base/src/provider/account_failover.rs
[anthropic]: https://code.claude.com/docs/en/legal-and-compliance.md
[openai]: https://openai.com/policies/row-terms-of-use/
[telemetry]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/TELEMETRY.md
[license]: https://github.com/1jehuang/jcode/blob/0cc049e7e7942691b32d52e7e6a2277d0a21509f/LICENSE
[greplicense]: https://github.com/1jehuang/agentgrep/blob/ff7ba82913f4c3a1d69062767d7661de7de80e4b/Cargo.toml
