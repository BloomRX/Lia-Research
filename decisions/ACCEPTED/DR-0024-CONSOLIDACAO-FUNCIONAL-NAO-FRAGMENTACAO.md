# DR-0024 — Consolidação funcional, não fragmentação (determinação transversal do proprietário)

| Campo | Valor |
|---|---|
| ID | DR-0024 |
| Estado | **ACCEPTED** (determinação do proprietário, 2026-11-29) |
| Decisor | proprietário BloomRX |
| Data da decisão | 2026-11-29 (mensagem "DIRETRIZ TRANSVERSAL — CONSOLIDAÇÃO FUNCIONAL, NÃO FRAGMENTAÇÃO") |
| Alcance | **GOVERNANÇA** — política de recomendação do Research e classificação dos repositórios da casa; **não** aprova adoção, integração ou refatoração em nenhum app |
| Número | **`DR-0024`, não `DR-0021`.** Os ids `DR-0020`–`DR-0023` estão **reservados por referência** sem arquivo (`RESEARCH-INDEX.md` §4-bis: `DR-0020` manifesto de Skill · `DR-0021` proveniência `schemaVersion: 3` em `LR-LIC-004` · `DR-0022` Grant/Lease/AuditRecord · `DR-0023` ADRs de UI), e `DR-0019` já está em uso duplo (proposta no mesmo §4-bis **e** arquivo aceito). Pegar 0021 usurparia uma citação existente em `audits/TECH-TRANSFER-2026-11-28.md`, `cross-project/licensing/ASSET-PROVENANCE-REGISTRY.md` e `repositories/superpowers/REPORT.md`. A fila para reconciliar os ids é o item **36** de `RESEARCH-BACKLOG.md` §5 |
| Pesquisas relacionadas | as 47 linhas de `data/inventory/internal-components-2026-11-28.tsv` · as 47 de `data/inventory/internal-recovery-tracking-2026-11-29.tsv` · `audits/TECH-TRANSFER-2026-11-28.md` · `audits/INTERNAL-RECOVERY-2026-11-28.md` · `audits/RECOVERY-FOLLOWUP-2026-11-29.md` |
| Onde é aplicado | `MISSION.md` §4.1 (o que pode recomendar) · `governance/RESEARCH-GOVERNANCE.md` §6.1 e §7 · `data/inventory/internal-consolidation-map-2026-11-29.tsv` (as 47 linhas relidas) · §5 dos 6 `projects/*/INDEX.md` de handoff |
| Reversível? | sim — é política de método; reverter não invalida medição, dossiê nem evidência já registrados |

---

## 1. O que o proprietário determinou

Texto da diretriz, nos termos dela, reduzido às cinco obrigações operacionais:

1. **A recuperação não pode resultar em criação indiscriminada** de módulos, aplicativos, serviços ou
   interfaces independentes.
2. **A separação histórica dos repositórios não é arquitetura.** `3d-create`, `3d-sprite`, `ChibiCreate`,
   `animations-free` e `ComfyUI_Colab` são **origens tecnológicas**, não fronteiras arquiteturais.
3. **Agrupar por finalidade, afinidade funcional e experiência do usuário**, com famílias amplas como
   referência (Produção 3D · Produção 2D · Animação e movimento · Efeitos visuais · Infraestrutura
   transversal de produção) — sem obrigação de criar exatamente quatro módulos.
4. **Centralizar e reutilizar** gestão de projetos, Asset Bank, catálogo de capacidades, provedores,
   backends, workflows, receitas, histórico, proveniência, licenciamento, validação e exportação;
   preservar modularidade interna **sem expor complexidade ao usuário**.
5. **Princípio de adoção em 5 perguntas**, antes de recomendar ou implementar qualquer módulo novo.

## 2. Por que isto é governança do Research, e não decisão de produto

A diretriz muda **o que a pesquisa tem direito de propor**, não o que um app executa. Ela não autoriza
mudança de arquitetura em Forge, Studio, Agent Hub, Desktop ou Model Lab — que continuam decidindo por
conta própria, com registro nos repositórios deles (`decisions/README.md` §2 e §4). O que muda aqui é o
filtro por onde uma recomendação passa antes de sair desta base.

## 3. Consequência verificada sobre o trabalho já publicado

| Checagem | Resultado medido |
|---|---|
| Alguna das 47 linhas da matriz recomenda módulo novo? | **Nenhuma.** Na coluna `classificacao`: *Candidato à reutilização* 25 · *Candidato à adaptação* 10 · *Pendente de validação* 4 · *Referência técnica* 3 · *Já incorporado* 2 · *Bloqueado* 2 · *Obsoleto* 1. No verbo declarado de `estrategia`: `reutilizar` 35 · `adaptar` 5 · `não reutilizar` 3 · `recuperar` 1 · `já incorporado` 1 · `consolidar em um` 1 · `atualizar` 1. |
| Alguma das 6 oportunidades complementares da rodada 34 propõe serviço/interface novo? | **Nenhuma.** Todas são "ligar as pontas": fixture na frente de qualidade, convergência de dois verificadores, registro de lacuna, 6 casos de portão, uma linha de política, uma ficha rebaixada. |
| Os handoffs criam módulos por repositório de origem? | **Não.** Um handoff é 44 linhas por *produto destino*, não por repo de origem; 26 das 47 linhas já eram multi-produto. |
| A palavra «criar» aparece em `estrategia`? | Em **3** células apenas, e sempre **negando** criação: `E-E3` «**sem criar estrutura nova**», `E-E5` «**não criar o sexto**» (DevKit), `E-E9` «**não criar o terceiro**» (CI). A matriz já estava do lado da diretriz antes de a diretriz existir. |
| Algum projeto de jogo entrou como candidato a módulo? | **Não.** `maidcafe`, `waifus` e `ProjectRacers` não aparecem em nenhuma linha da matriz: os três são **inacessíveis** nesta sessão (403) e nunca foram lidos. |
| Houve capacidade duplicada criada pela pesquisa? | **Não** — e a própria base já combatia isso: o item `E-E5` existe porque **o DevKit está em 5 cópias divergentes** (69.003 · 67.982 · 64.159 · 63.959 · 63.586 B), e a recomendação é nomear **uma** canônica, não escrever a sexta. |

**Nenhuma recomendação publicada precisou ser retirada ou rebaixada por esta diretriz.** Ela muda o
critério obrigatório para as próximas rodadas e torna explícito o que já era prática.

## 4. O princípio de adoção, como a base passa a aplicá-lo

Antes de recomendar módulo novo, responder na própria linha da recomendação:

| # | Pergunta | Se a resposta é sim |
|---|---|---|
| 1 | A capacidade **já existe** (no produto, nesta base, ou na casa)? | não escrever código novo: apontar o ponteiro |
| 2 | Ela pode **evoluir um componente existente**? | recomendar extensão do componente nomeado |
| 3 | Ela deve ser **compartilhada** entre áreas? | uma implementação, N consumidores; nunca dois portões privados |
| 4 | Basta um **adaptador/fachada**? | camada fina sobre o que existe; módulo nenhum |
| 5 | Nada disso fecha e ela **precisa** de módulo independente? | só então propor, com o custo de manutenção declarado e decisão do dono |

Aplicado às 47 linhas (coluna `pergunta_do_filtro_que_resolve` do mapa): **1 → 8 · 2 → 15 · 3 → 14 ·
4 → 7 · fora do filtro (risco/passivo) → 3 · 5 → 0**. Ou seja: **zero linhas desta recuperação chegam à
pergunta 5.**

## 5. Classificação dos repositórios da casa (a taxonomia que o dono definiu, aplicada)

Dez classes: produtos do ecossistema Lia · projetos de jogos · ferramentas experimentais · bibliotecas ·
pipelines · adaptadores · infraestrutura · laboratórios · acervos de pesquisa · ambientes de validação.

| Repositório (`BloomRX/*`) | Classe | Estado de leitura nesta sessão |
|---|---|---|
| `Lia-Studio` · `Lia-AgentHub` · `Lia-Project` | **produto do ecossistema Lia** (Studio, Hub, Desktop) | legível (main + branches) |
| `Lia-Forge` | **produto do ecossistema Lia** | 403 — existe, privado, não lido |
| `Lia-Research` | **acervo de pesquisa** (esta base) | legível |
| `3d-create` | **ferramenta experimental** + acervo de terceiros versionado | legível |
| `3d-sprite` | **ferramenta experimental** (pipeline 2D, SpriteForge) | legível |
| `ChibiCreate` | **pipeline experimental** (ComfyUI + portões de qualidade) | legível |
| `ComfyUI_Colab` | **pipeline** (Colab/ComfyUI) + acervo de licenças | legível |
| `animations-free` | **biblioteca** + acervo de modelos (mocap/text-to-motion) | legível |
| `LiaVoiceStudio` | **laboratório** (medição em Windows/AMD) | legível |
| `Lia-Go` | app + API + docs — **a confirmar** com o dono | legível |
| `SilksongREA` | **projeto de jogo** usado como kit de clean room — **a confirmar** | legível |
| `Lia-VRM-Tests` | **ambiente de validação** (anunciado; `main` = 1 arquivo / 15 B) | legível |
| `BloomStudios-Branding-Review-TEMP` | **acervo temporário** de revisão de marca | legível |
| `maidcafe` · `waifus` · `ProjectRacers` | **projetos de jogos** (nome `ProjectRacers` confirmado como 403 em 2026-11-29: existe e é privado; `MaidCat-Cafe`, `project-racers`, `Project-Racers` e `Project-Racers-Game` dão 404) | ilegíveis — nenhuma alegação feita sobre eles |
| `agentgamedocs` · `AgentToLia` · `localqwen` | **a confirmar** pelo dono | 403 — privados, não lidos |

Regra que decorre da tabela: **nenhum repositório de jogo entra como módulo** do Forge, do Studio ou do
Hub. Jogo é **consumidor** dos produtos e **ambiente real de validação**. Ferramenta genérica desenvolvida
dentro de um jogo pode ser avaliada para reaproveitamento **linha a linha**, sem trazer regra de gameplay,
identidade artística ou componente específico do jogo.

## 6. Efeito sobre a frente Forge

As 18 linhas `F-A*` da recuperação, relidas por família (coluna `familia_funcional` do mapa, não pelo repositório de origem):
**Infraestrutura transversal 8 · Produção 3D 5 · Produção 2D 3 · Animação e movimento 2 · Efeitos visuais 0**.
Distribuição por frente, no mesmo critério: `H-B*` 5 = Infraestrutura · `S-C*` 5 = 2 Infra + 1 animação + 1 2D + 1 acervo ·
`D-D*` 5 = 2 Infra + 2 voz + 1 animação · `E-E*` 11 = 9 Infra + 2 acervo · `R-*` 3 = fora das famílias. Consequências práticas:

- **Efeitos visuais: 0 candidatos** nesta recuperação. Não se cria a família como módulo só porque ela
  existe na taxonomia conceitual — fica como família sem linha, e o dono decide se algo a preenche.
- Capacidades que atravessam (animação, spritesheet, texturização, exportação) ficam **uma vez só**,
  marcadas `transversal = sim` em **26** das 47 linhas.
- Os **12 itens** de centralização nomeados na diretriz (gestão de projetos, Asset Bank, catálogo de capacidades,
  provedores, backends, workflows, receitas, histórico, proveniência, licenciamento, validação, exportação) já têm
  **dono de registro nesta base** — `E-E7` é literalmente "registro de capacidades do ecossistema". Nada disso pede app novo.

## 7. Limites desta decisão

1. Não altera nenhum arquivo de produto (nem nesta sessão, nem por procuração futura).
2. Não promulga licença de nada; a regra de licença por artefato continua item de fila (`RESEARCH-BACKLOG.md` §5, itens 22 e 29).
3. Não reclassifica por conta própria `Lia-Go` e `SilksongREA`: marca como **a confirmar** e segue.
4. Não apaga histórico nem move branch — o `DevKit` em 5 cópias continua as 5 cópias; a pesquisa pede uma canônica.
5. Não converte esta diretriz em `DECIDIDA` para nenhum dos 32 componentes em espera.
