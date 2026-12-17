# DR-0026 — Calibração da checagem de upstream

| Campo | Valor |
|---|---|
| ID | DR-0026 |
| Alcance | **GOVERNANCA** — protocolo de verificação da base de pesquisa; não aprova adoção de tecnologia nem reclassifica ficha |
| Estado | **PENDING** |
| Dono | Lia Research |
| Data | 2026-12-17 |
| Pesquisa | reauditoria das 114 fontes (`audits/UPSTREAM-DELTAS-2026-12-17.md`) |
| Preserva | DR-0024 (consolidação funcional) e DR-0025 (motor próprio do Forge) — esta decisão não toca em nenhum dos dois |

## Situação

A matriz de 2026-12-16 (PR #29) respondeu "**mudou desde ontem?**" para 114 fontes e concluiu que quase nada tinha mudado: 112 de 114 carregavam a mesma release estável. A reauditoria de 2026-12-17 respondeu "**existe algo publicado desde o pino?**" e obteve **42 fontes com release estável posterior ao pino** — o inverso prático da conclusão anterior.

Duas causas, ambas de protocolo:

1. **Relógio errado.** Comparar contra a data da última coleta, e não contra a data do pino de cada ficha, torna a matriz obsoleta no dia seguinte e produz "sem novidade" como artefato de janela.
2. **Falha de coleta lida como resultado.** A primeira passagem de releases devolveu "zero releases pós-pino" porque tratava **erro da API como lista vazia**. Foi publicada internamente antes da checagem. A reescrita com 3 tentativas e status HTTP por linha devolveu 114/114 `OK` e os 42 releases.

## Proposta

**P1 — dois relógios, sempre.** `stable`/`prerelease`/`tag_sample` comparam contra a coleta anterior (detecta novidade de hoje). **Decisão de ficha** compara contra a **data do pino** (detecta o que nós ainda não vimos). A matriz de deltas carrega obrigatoriamente `pino_sha`, `data_pino`, `release_pos_pino`.

**P2 — contagem com teto é piso.** Onde a API limita (`300` arquivos por página do `compare`, sentinela `10000` commits), a linha declara piso na própria matriz e o porte vem de corpo de release/tag, não de contagem. Nesta rodada: 42 fontes com 300 arquivos, 3 com commits saturados.

**P3 — sinal de licença não é contagem.** A coluna de licença só autoriza a frase "licença mudou" quando a linha da tabela de arquivos existe (nome + `added`/`modified` + `+/−`). Falsos positivos documentados: arquivos de UI com "notice" no caminho (`update-notice.ts`, `crash_notice.rs`, `LinkLoginNotice.tsx`) e o texto padrão do GPLv3 §7 dentro do `LICENSE` de um projeto sem exceção própria.

**P4 — três caminhos que não se misturam.** (a) **triagem** (porte + impacto + próximo teste, que é o que a PR #30 entrega); (b) **parecer de direitos** (leitura integral do texto, aplicado ao pino); (c) **execução** (medição no recorte Windows/Ryzen 5 5500/RX 580/16 GB). Uma linha `MATERIAL` não virou capacidade, compatibilidade nem recomendação de adoção. Nota de autor é sempre `REPORTED`.

**P5 — fontes sem pino têm base declarada.** Se a ficha não tem pino, a base alternativa é o **primeiro release estável posterior à data da ficha**, e a linha fica `INDETERMINADA` no diff (9 casos nesta rodada, 6 deles com release novo). Nunca inferir pino.

**P7 — cobertura se mede contra o índice mesclado + as PRs abertas.** O catálogo da main não é o universo: `LR-AGENT-021` (`1jehuang/jcode`) existe na PR #20 e é reusado na PR #22; `LR-FORGE-060/061/065/067` vivem nas PRs #24/#16/#23/#27; a matriz de 588 fontes mora na PR #29. Antes de afirmar "ficha inexistente", "sem equivalente no índice" ou "fonte nunca vista", a checagem inclui `gh pr list --state open` e o `catalog/catalog.tsv` de cada head. Nesta rodada essa regra nasceu de um erro meu: afirmei que `LR-AGENT-021` não existia e confundi `1jehuang/jcode` com `JCodesMore/ai-website-cloner-template`.

**P8 — pino com janela de release.** Registrar, junto do SHA pino, a release vigente na data do pino. O pino `0cc049e7` do jcode (2026-12-14T07:06:18Z) foi superado pelo v1.8.0 **onze minutos depois**; sem a release de referência, o pino parece atual e já não está.

**P6 — ferramenta certa por fonte.** Diff de código = API de `compare` do GitHub. **Release estável = API de `releases`** (o `tag_sample` do `repos` não basta). Pesos = página do cartão do modelo + árvore de arquivos de licença. Repositórios privados ou ilegíveis para o token da sessão = **`NOT VERIFIABLE`**, nunca "não existe".

## Critério de aceite

A adoção desta decisão está concluída quando:

- [ ] `tools/check_upstream.py` emitir, por fonte, `pino_sha`, `data_pino` e `stable_publicada_pos_pino` (o subcomando `snapshot` da PR #29 cobre `stable` contra a coleta anterior; falta o relógio do pino).
- [ ] A matriz de deltas tiver colunas de piso/saturação e nenhuma contagem agregada de licença sem a tabela de arquivos correspondente.
- [ ] As 9 fontes sem pino receberem pino novo ou base alternativa registrada (D5 do handoff).
- [ ] Os testes mínimos do ranking estiverem em `data/testing/test-log.tsv` com `not_tested` preenchido.
- [ ] A matriz declarar `origem_cobertura` por linha, distinguindo medido nesta rodada (114), reutilizado da PR #29 (19) e verificado por canal próprio (2), e as 24 fontes de pesos tiverem dono de leitura.
- [ ] Antes de publicar qualquer "não existe", houver checagem das PRs abertas (P7).

## O que fica aberto

- Se a exceção de scripting do SculptForge muda a classificação de `LR-FORGE-002` (item 1 do ranking) — **parecer de direitos, não decidido aqui**.
- Qual caminho de release de marca d'água a casa adota, dado que o cartão de um VAE MIT desliga a marca d'água do base em duas linhas (item 18 do ranking).
- Se o checkpoint semanal vive em `data/upstream/checkpoints/` (convenção da PR #29) ou continua em `data/inventory/` nesta base — depende de qual índice for o de referência na integração.
