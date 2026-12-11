# Fundação tecnológica do Lia Forge Engine

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-051` |
| Data | 2026-11-29 |
| Checkpoint base | `50134d91c2b043465b19dd28c75e6e5004dfbe71` |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | LOCAL_SMOKE_PASS, fixtures sintéticas em Linux |
| Recomendação | ADAPT, integração experimental no Forge existente |
| Decisão de adoção | **direção aprovada pelo proprietário** (`DR-0025`, 2026-11-29): motor de produção próprio e independente; **stack, bibliotecas e primeiro piloto continuam pendentes do dono** — ver §6 e a seção de gates |
| Projetos beneficiados | Lia Forge, Lia Research, Lia Studio, Lia Agent Hub, Lia Desktop e Lia Design Foundation |

**Primeira capacidade candidata.** Produzir um conjunto de assets de jogo a partir da mesma receita no Forge atual. Começar pelo farol cinético do laboratório, cuja geometria, animação de partes, ilustração, sprites, partículas e SFX compartilham identidade e evento. Usar a mesma operação de domínio para edição manual, CLI, MCP e lotes, além da mesma trilha de validação e publicação. Preservar Blender e ferramentas autorizadas como capacidades opcionais. A escolha de um worker nativo pesado vem depois da comparação no Windows.

| Entrega | Documento |
|---|---|
| A · O que o Forge deveria produzir e como avaliar quatro projetos representativos | [Mapa de capacidades](docs/MAPA-CAPACIDADES.md) |
| B · Caminhos de reuso a partir da pesquisa pública | [Recuperação](docs/RECUPERACAO.md) · [ArtCraft](docs/ARTCRAFT.md) · [Apps criativos](docs/REFERENCIAS-CRIATIVAS.md) · [Geometria, cor e formatos](docs/FUNDAMENTOS-GRAFICOS.md) · [Física e DSP](docs/FISICA-ANIMACAO-AUDIO.md) · [Origem e direitos](docs/DIREITOS.md) |
| C · Cinco alternativas de arquitetura, fronteira de domínio, edição e execução | [Arquitetura](docs/ARQUITETURA.md) |
| D · Evolução, migração, distribuição e critérios por etapa | [Plano incremental](docs/PLANO-E-DECISOES.md) |
| E · Resultados de três provas reproduzíveis | [Produção integrada](experiments/integrated/README.md) · [Geometria e UV](experiments/geometry/README.md) · [Física e áudio](experiments/motion/README.md) |
| F · Decisões de propriedade, tecnologia, produto e prioridade | [Painel de decisão](docs/PLANO-E-DECISOES.md#painel-para-a-decisão-humana) |
| G · Handoff para Codex Principal e requisitos para Design Foundation | [Sequência inicial](docs/PLANO-E-DECISOES.md#handoff-para-codex-principal) · [Protocolo Windows](docs/WINDOWS.md) |

![Comparação da produção de quatro variantes sintéticas](results/production-comparison.png)

A imagem usa os renders produzidos pelo laboratório. O candidato de contorno foi editado por parâmetros numéricos. A avaliação artística, edição manual em GUI, versão generativa autorizada e tempo de operação humana permanecem pendentes. As quatro variantes produziram GLB sem erros nem avisos pelo Khronos Validator e reproduziram uma animação de partes no Three.js. O teste de volumes e UV encontrou 69,66% de ocupação, com 9 charts, em atlas de dimensão métrica registrada. A prova de física compartilhou contato entre movimento, áudio e imagem. [Result. integrado](experiments/integrated/results/comparison.json) · [Validador e consumidor](experiments/integrated/results/consumer.json) · [Geometria](experiments/geometry/result-linux/result.json) · [Física e SFX](experiments/motion/results/results.json)

## Checkpoint de continuidade

- A base foi conferida na branch de desenvolvimento do Lia Research. As 371 investigações registradas, 464 pendentes, dossiês, provas anteriores e quarentena HairDeck seguem no checkpoint de origem e na [issue #1](https://github.com/BloomRX/Lia-Research/issues/1). O inventário desta missão tem seu próprio recorte técnico. A consolidação segue a [DR-0024](https://github.com/BloomRX/Lia-Research/blob/50134d91c2b043465b19dd28c75e6e5004dfbe71/decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md).
- [Inventário ArtCraft](results/artcraft-inventory.tsv), [pins públicos](results/upstreams.tsv) e [revisão seletiva de open-3d-skills](../../repositories/open-3d-skills/REPORT.md). A comparação requer referência de configuração, testes, versões e origem a cada nova rodada. Evidência de execução dos Crafting Apps, liberação binária das dependências e fontes primárias de Noct seguem pendentes.
- Preservar os casos negativos no próximo piloto. A timeline inválida foi recusada. A resolução CJS/ESM do consumidor exigiu correção, documentada na prova. A largura e altura reais do atlas exigem conferência antes do empacotamento. O escopo de colisão e sincronismo deste estudo é sintético. Medir Windows em Ryzen 5 5500/RX 580 2048SP com 16 GB, registrar backend/driver e comparar a qualidade, latência e memória com a implementação de referência. [Procedimento](docs/WINDOWS.md)
- Metodologia de eficiência aplicada ao contexto. Usaram-se índices e pontos de entrada, leitura seletiva e inventário determinístico de versões. Foram mantidos erros, fontes, licenças, avisos e hashes. Consumo efetivo de cota ou tokens cobrados não esteve observável. [Contrato do Agent Hub](https://github.com/BloomRX/Lia-AgentHub/blob/00613b87452211ee80aa752c7cb002a9f5d567f2/docs/operations/SKILL-CONTEXT-SELECTIVE.md)

As linhas deste estudo estão prontas para integração no esquema vigente. A matriz histórica e o log geral continuam na revisão de base. [Linha de licença](results/license-append.tsv) e [registro de execução](results/testing-append.tsv) são os apêndices que aguardavam essa revisão; em 2026-11-29 a revisão foi feita e eles entraram nas rotas canônicas desta base — `data/inventory/license-matrix.tsv` (84 linhas) e `data/testing/test-log.tsv` (62 linhas) — só com as linhas novas, com os cabeçalhos comparados campo a campo antes de anexar e a base histórica intocada. O que ficou fora desta base é o `.zip` recebido (49 peças já decompostas aqui) e o link da pasta de origem, que não é material de pesquisa.

## 6. Conferência desta integração (2026-11-29)

Seção escrita por quem integrou o pacote, não pelo autor do estudo. Nada aqui reabre a investigação: é a checagem do
que o próprio pacote alega, feita contra a fonte e contra a máquina desta revisão. Os números abaixo substituem
“confiar” por “conferir”; nenhuma conclusão do estudo foi alterada.

**Proveniência.** O pacote chegou como um único arquivo (`LIA-FORGE-ENGINE-PACOTE-PARA-INTEGRACAO.zip`, 170.504 B,
SHA-256 `622f116e77537e164a439f8e3536110279d775d0fa51d74b8666c25eabb8c4c6`) com **49 entradas** e 340.226 B
descompactados, em pastas que já eram as do Lia Research. A base declarada — `50134d91c2b043465b19dd28c75e6e5004dfbe71`
— foi conferida: é exatamente a ponta publicada da branch nesta data, então o estudo não partiu de um checkpoint
fantasma nem de um estado só local. `LR-FORGE-050` e `LR-FORGE-051` estavam **livres** na base e foram usados sem
renomear nada. As cinco rotas de leitura indicadas no `INTEGRACAO.md` do pacote foram seguidas, e as duas linhas de
anexo (`results/license-append.tsv`, `results/testing-append.tsv`) entraram nas matrizes canônicas só depois de os
cabeçalhos serem comparados campo a campo com os das matrizes de destino (15 e 10 colunas, iguais).

**O dossiê `LR-FORGE-050`, conferido na fonte.** O pino `53beb899e77f65d50160a3765f36f5ddb8b3c19b` de
`moh4696/open-3d-skills` foi baixado e medido nesta revisão: **64 arquivos** na árvore, **8** pastas de skill, as 8
com `SKILL.md`, **11** arquivos `.py` — e os 11 passam no `ast.parse` da biblioteca padrão, exatamente como §1 e §10
afirmam. Os **19** pares `bytes`/`sha256` de `results/open-3d-source-survey.json` batem **19/19** com os arquivos
reais do pino. O `LICENSE` é MIT com `Copyright (c) 2026 exploraX`, como §9 descreve. Um detalhe do anexo: o campo
`repository` do JSON grafa `Moh4696/open-3d-skills`, com maiúscula; o nome canônico é minúsculo — o pino resolve do
mesmo jeito, e a ficha usa a grafia correta. `external_scripts_executed: 0` é coerente com a ausência de execução.

**A prova integrada foi reproduzida nesta máquina, e bate byte a byte.** Com os dois comandos do README do
experimento (`python3 -B engine_lab.py project.json build/single` e `python3 -B verify_lab.py build/verification
--trials 7`), em outro kernel (Linux 6.1.158 vs 6.18.57), outra glibc (2.36 vs 2.41) e outro Python (**3.11.2 vs
3.12.14**), as **4/4** variantes reproduziram a mesma `revision` e **5/5 artefatos idênticos** por caso (GLB, atlas,
poster, SFX, timeline), com `invalidTimelineRejectedBeforePublishing`, `stylePreservesGeometry` e
`contourPreservesAudio` iguais. Os tempos **não** são comparáveis entre hosts (p50 193,7 ms aqui contra 155,2 ms no
estudo, por exemplo) — e é por isso que a comparação válida é a de hashes, não a de milissegundos. Evidência:
`data/testing/r07-forge-engine/integrated-reproduction-2026-11-29.json`; o log de testes ganhou a linha correspondente.
Nas fixtures recebidas, os cinco artefatos de `results/sample/` também batem com o `receipt.json` e com o
`comparison.json` (5/5 em bytes e SHA-256).

**O que NÃO foi reproduzido aqui, e continua `REPORTED` nesta base.** A prova de geometria/UV exige os wheels pinados
em `requirements-linux-cp312.txt` (hashes de distribuição para **cp312**; esta sandbox roda 3.11.2) e a de
física/áudio exige `@dimforge/rapier3d-deterministic-compat` e `jolt-physics` via npm. Nenhum dos dois ambientes foi
reconstruído nesta revisão — não por bloqueio, mas porque recriar o ambiente fixado é trabalho do piloto, não da
integração. As afirmações internas dessas duas provas foram conferidas **nos arquivos**: `covered_area_normalized =
0.6966470614512463` (os “69,66%” do digest), `chart_count = 9`, `atlas_count = 1`, dois casos inválidos rejeitados
(`Error.NotManifold`, `Error.NonFiniteVertex`), os seis volumes analíticos iguais aos esperados, e — na física — o
mesmo `tick = 148.000` de contato entre movimento e imagem com `event_sample_index = 29.600` a 48 kHz
(148.000 / 240.000 × 48.000 = 29.600 ✓) e o passo 61 idêntico nos dois solvers.

**A conferência de dimensão que o §“Checkpoint” pedia foi feita.** O atlas métrico da prova de geometria é
`extent = [537, 543]` (`atlas.width`/`atlas.height`); o `atlas.svg` do mesmo diretório tem canvas fixo de 520×542
por construção (o desenho normaliza os charts numa caixa de 504 px), então **não** serve como medida de atlas — o
número a usar é o do JSON. Na prova integrada, o PNG mede **480×384** e o poster **192×144**, exatamente os valores
declarados em `atlasPixels` e `posterPixels`; a imagem deste documento (`results/production-comparison.png`) mede
850×627.

**Peneira de publicação.** O pacote passou pela checagem que este repositório exige por ser público: caminhos locais
absolutos, endereços de e-mail, segredos e tokens → **0 ocorrências** nos 49 arquivos; cabeçalhos de copyright de
terceiros dentro do código enviado → **0**; nomes ou dados dos projetos internos da casa dentro dos anexos de
terceiros (`artcraft-inventory.tsv`, `upstreams.tsv`, o JSON de levantamento) → **0**, as duas tabelas só contêm
repositórios públicos e metadados públicos (86 linhas de inventário: 29 com pino, 49 com SPDX declarado, 5
arquivadas; 66 pins de upstream); **32** domínios linkados, todos públicos (66 ocorrências de github.com mais w3.org, registry.khronos.org,
registry.npmjs.org, openusd.org, materialx.org, OTIO/OCIO em readthedocs, rapier.rs, miniaud.io, sqlite.org,
sidefx.com, openraster.org, blender.org, aseprite.org, vrm.dev e modelcontextprotocol.io); os 8 links `BloomRX` são
ponteiros pinados por SHA (7 em `50134d9`, 1 em `Lia-AgentHub@00613b8`) mais uma issue — nenhum endereço privado, IP
ou host de telemetria. Rede: **nenhum** script importa `requests`, `urllib` ou `socket`; as quatro únicas ocorrências
de `subprocess` no pacote estão em `verify_lab.py`, invocando `sys.executable` sobre o `engine_lab.py` vizinho. Os binários incluídos são artefatos sintéticos do próprio estudo, gerados pelos scripts que o acompanham,
com SHA-256 registrado — por isso entram. O que **não** entra: o contêiner `.zip` (seria duplicar 49 arquivos), que
fica preservado fora do repositório com o hash acima, e o link da pasta de origem, que não é material de pesquisa.
Nada foi retido por restrição de privacidade: a peneira não achou o que reter. O que não pôde ser publicado **não é
deste pacote**, e continua sendo o que a base já registrava — os projetos de jogo da família permanecem citados
apenas como consumidores e ambientes de validação, sem conteúdo lido.

**Duas correções feitas na integração, pequenas e registradas.** (1) `docs/MAPA-CAPACIDADES.md` definia
“Primeira produção” como “o primeiro kit integrado **na seção 7**”, mas o documento tem seções 1 a 4 — a definição foi
reatada à coluna `Horizonte`, onde as 13 linhas marcadas estão, sem mudar critério algum. (2) Nada mais: as
afirmações de ambiente, versões e hashes conferiram, e o `README.md` deste repositório foi atualizado por medição
(84 objetos · 88 linhas em §1 · 62 linhas no `test-log.tsv` · 267 `.md`), não por confiança no que o pacote dizia.

**O que a integração não muda.** Decisão de adoção de stack, biblioteca, pacote ou piloto; nada de produto foi
tocado; as quatro camadas continuam separadas — direção aprovada (`DR-0025`), recomendação (este digest e a via A–H
de `LR-LIC-007`), direitos verificados (`docs/DIREITOS.md`, por rota e por componente) e homologação técnica (o
`test-log.tsv`, com Windows e GPU em `NOT RUN`). A aprovação registrada é de **direção**; a prova acima sustenta que
o caminho é exequível em escopo sintético, não que o produto deva ser reescrito.


## 7. Anexos recebidos na retomada de 2026-12-03

Duas provas do pacote `LIA-RESEARCH-RETOMADA-ARENA` pertencem a este estudo e entraram como anexos seus, no mesmo
formato das três anteriores (script + entradas + evidência + README), sem linha própria no índice:

| Anexo | O que mede | Estado |
|---|---|---|
| [`experiments/views/`](experiments/views/CONSOLIDACAO.md) | cobertura real de atlas contra cobertura medida, vistas reservadas, isolamento de camada de pintura e alfa de borda de sprite | `LOCAL_SMOKE_PASS` reproduzido: 8/8 artefatos com SHA-256 idêntico ao declarado e ao embarcado |
| [`../agents/experiments/level-blocking/`](../agents/experiments/level-blocking/README.md) | gargalo físico vs conectividade topológica a partir da mesma planta 2D, em colisores 3D | `NOT_RUN` em Godot nesta sandbox; conferência analítica em Python fecha 3/3 fixtures e o log do fracasso inicial |

As linhas de [`docs/MAPA-CAPACIDADES.md`](docs/MAPA-CAPACIDADES.md) que essas provas tocam
(*Sprites, atlas e flipbooks* · *Câmeras, lentes, enquadramento e luz* · *Pintura e projeção 3D* ·
*3D para sprites, LOD e colisores* · *Perfis por plataforma*) ganham evidência anexa, não mudança de critério:
os gates de render, mips, edição e UV continuam abertos e a escolha de stack, bibliotecas e piloto continua
pendente do proprietário (`DR-0025`). O log geral registra as duas execuções
(`data/testing/test-log.tsv`, linhas de 2026-12-03).
