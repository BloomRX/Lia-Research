# Hindsight

| Campo | Valor |
|---|---|
| ID | `LR-AGENT-030` |
| Tipo | repositorio |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | NOT_RUN |
| Decisão de adoção | — (nenhuma registrada) |
| Prioridade | P0 |
| Categoria | agents |
| Projetos beneficiados | Lia Desktop, Lia-Project, Agent Hub |
| Fontes | [Árvore no pino](https://github.com/hindsightai/hindsight/tree/c48e03cb5a40892b520a85688cea0569a357c4c8) · [Releases oficiais](https://github.com/hindsightai/hindsight/releases) |
| SHA completo | `c48e03cb5a40892b520a85688cea0569a357c4c8` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** — GitHub API e árvore no pino |
| HEAD atual | `c48e03cb5a40892b520a85688cea0569a357c4c8` |
| Versão/commit analisado | `c48e03cb5a40` da branch `main` |
| Data | 2026-12-17 |
| Última verificação | 2026-12-17 |
| Próxima revisão | 2026-12-24 |
| Upstream conferido | 2026-12-17 · HEAD `c48e03cb5a40` · estável `v1.3.2` · pré-release `—` |
| Recomendação | **ADAPT** |
| Licença | MIT |
| Confiança | Alta para evidência estática citada. Desempenho e ambiente-alvo pendentes. |

## 1. Identificação e escopo

A ficha descreve banco de memória e relógio do evento, com base na árvore e documentação fixadas no cabeçalho.

## 2. Evidência e estrutura observada

A API Python separa bancos e operações de ingestão (`retain`), busca (`recall`) e síntese (`reflect`). A busca executa quatro estratégias em paralelo, semântica, BM25, travessia de grafo e temporal, com fusão e reranking. `query_timestamp` ancora janelas relativas e recência, uma distinção útil para replay. A API não oferece garantia de reconstrução integral do estado histórico apenas por esse parâmetro. O consolidator gera observações, registra os fatos-fonte e pode manter histórico limitado de revisões quando a configuração de histórico está ligada e a evidência sustenta, refina ou contradiz uma observação; é aprendizado por atualização de memória estruturada. O orçamento de `recall` tem níveis, mas `max_tokens` mede apenas o texto dos fatos retornados e admite exceção se só o melhor fato for elegível. O custo da recuperação inclui embeddings, busca, reranking e eventualmente inferência adicional. [Código da busca](https://github.com/hindsightai/hindsight/blob/c48e03cb5a40892b520a85688cea0569a357c4c8/hindsight-api-slim/hindsight_api/engine/memories/pg/recall.py) · [Consolidação](https://github.com/hindsightai/hindsight/blob/c48e03cb5a40892b520a85688cea0569a357c4c8/hindsight-api-slim/hindsight_api/engine/consolidation/consolidator.py) · [Contrato recall](https://github.com/hindsightai/hindsight/blob/c48e03cb5a40892b520a85688cea0569a357c4c8/skills/hindsight-docs/references/developer/api/recall.md)

## 3. Dependências e fronteiras

**ACL e isolamento de provedores.** A licença raiz é MIT, copyright Vectorize AI, Inc., organização anterior do mesmo projeto. A implantação usual combina PostgreSQL/pgvector e provedores configurados de geração, embeddings e reranking; o README lista Ollama, LM Studio e llama.cpp como opções locais de geração. Validar separadamente origem, licença, configuração e necessidade de rede dos pesos e dependências. Há testes upstream de ausência de consultas sensíveis nos logs de falha de recall/reflect. Como o contrato também envia a consulta bruta ao reranker, bancos, ACL, isolamento do provedor, expurgo e revogação precisam de testes próprios. Sem execução local ou medição em Windows/16 GB/RX 580. [Licença](https://github.com/hindsightai/hindsight/blob/c48e03cb5a40892b520a85688cea0569a357c4c8/LICENSE) · [Implantação](https://github.com/hindsightai/hindsight/blob/c48e03cb5a40892b520a85688cea0569a357c4c8/README.md) · [Teste de privacidade dos logs](https://github.com/hindsightai/hindsight/blob/c48e03cb5a40892b520a85688cea0569a357c4c8/hindsight-api-slim/tests/test_recall_reflect_log_privacy.py)

## 4. Adequação ao Lia

Adaptar o vínculo fato→fonte→revisão e o tempo do evento ao contrato de memória associado à State Tree, preservando sua autoridade sobre estado vivo. Expor candidatos a recordação como resultados tipados, com origem, escopo, validade e identificadores auditáveis. Alethe mantém checkpoints operacionais e o Hub mantém conhecimento técnico por projeto; indexação própria em cada serviço duplicaria funções.

## 5. Build, testes e CI

Comparar recuperação seletiva existente com uma política autoral sobre fatos sintéticos contraditórios, incluindo horário do evento, registro tardio, consulta histórica, expurgo e revogação. Aceite inicial de zero vazamento entre bancos ou após revogação e recuperação da revisão esperada em todos os casos de ouro. Medir p50/p95, RAM, leitura de disco, chamadas, bytes e tokens por fase, registrando `not_reported` onde necessário. A designação P0 indica relevância da decisão de arquitetura. [Lia Research PR #29](https://github.com/BloomRX/Lia-Research/pull/29)

## 6. Riscos e caso negativo

Restore de backup também precisa respeitar expurgo e expiração.

## 7. Maturidade e recomendação

O adendo classifica prioridade separadamente da recomendação de reaproveitamento. A revisão de código/licença cobre os componentes e links citados nesta ficha.

## 8. Próximos passos

Aplicar o teste mínimo ao contrato existente e encaminhar o resultado ao responsável indicado no handoff.

## 9. Execução nesta rodada

Inspeção estática e consulta ao monitor. Execução de upstream, medições no alvo Windows e adoção pendentes.

## 10. Checkpoint

[Pinos, ordem de transferência e procedimento de monitoramento](../../audits/upstream-2026-12-16/ADENDO-2026-12-17.md).
