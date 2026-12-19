# Índice — Lia Agent Hub

---


> **Reauditoria de 2026-11-20.** Todo relatório externo listado aqui foi reavaliado
> nesta data (versão anterior, versão atual, mudanças, testes e conclusão). O detalhe
> está na seção `Reauditoria 2026-11-20` de cada `repositories/*/REPORT.md`;
> resumo por objeto em `audits/REAUDIT-2026-11-20.md`.

## 1. Pesquisa consolidada no Lia-Research

| ID | Tema | Relatório principal | Origem |
|---|---|---|---|
| `LR-CMP-007` | Broker, contexto seletivo e envelopes para coordenação de agentes | [Comparação UE 5.9](../../comparisons/UE59-AGENT-SWARM.md) | contrato supervisionado e medição M3 |
| `LR-LIC-001` | Licença e proveniência de Skills (consolidação) | `projects/lia-agent-hub/skills/SKILL-LICENSE-CONSOLIDATION.md` | `SKILL-LICENSE-AND-PROVENANCE-AUDIT.md` |
| `LR-AGENT-002` | Manifestos de workflow e skillsets | `repositories/claude-trading-skills/REPORT.md` | externo (novo) |
| `LR-AGENT-003` | Permissões com escopo, evidência por execução | `repositories/meldwork/REPORT.md` | externo (novo) |
| `LR-AGENT-004` | (rejeitado por licença) | `repositories/unslop/REPORT.md` | externo (novo) |
| `LR-AGENT-001` | Contrato de engine e guardrails | `repositories/openjarvis/REPORT.md` | externo (novo) |
| `LR-MCP-001` | Servidor MCP residencial | `repositories/ha-mcp/REPORT.md` | externo (novo) |
| `LR-FORGE-001` | Gerenciador de downloads com MCP | `repositories/misterdownloadmanager/REPORT.md` | externo (novo) |
| `LR-UI-002` | Contrato de revisão humana | `repositories/plannotator/REPORT.md` | externo (novo) |
| `LR-AGENT-006` | Catálogo de Skills/MCP (pesquisa do Studio) | `cross-project/agents/SKILLS-MCP-LANDSCAPE.md` | `ARENA-SKILLS-MCP-AGENT-TOOLS-RESEARCH.md` |
| `LR-LIC-005` | Licenças prontas: TASL (CC BY), Apache com NOTICE, `license:` no payload da Skill | `cross-project/licensing/READY-TO-USE-LICENSES.md` | derivado de 18 relatórios |
| `LR-STUDIO-004` | Superfície de agente por app: roots, token, consentimento, MCP stdio (precedente real) | `repositories/artcraft/REPORT.md` | pesquisa externa (novo) |
| `LR-AGENT-010` | Pacote de 8 Skills de edição (ArtCraft) — opção adicional, habilitada pelo usuário | `cross-project/agents/ARTCRAFT-SKILL-PACK.md` | derivado de `LR-STUDIO-004` |
| `LR-AGENT-011` | Memória compartilhada e handoff com dono/reivindicação única | `repositories/ai-memory/REPORT.md` | pesquisa externa (novo) |
| `LR-MODEL-006` | Orçamento por chave + failover para adapters de provider | `repositories/freellmapi/REPORT.md` | pesquisa externa (novo) |
| `LR-FORGE-025` | `shinshin86/still2rig-psd` — Skill de 462 linhas com números de tolerância, teto de chamadas e cláusula de não-uso; MCP do projeto declarado em `.codex/config.toml` com `approval: prompt` | `repositories/still2rig-psd/REPORT.md` §7 e §9 | pesquisa externa (novo) |
| `LR-STUDIO-013` | three.js r187 e o entorno de agente: o `llms.txt` **gerado** do JSDoc com §"Instructions for Large Language Models", o `img2threejs` que trata o `SKILL.md` como roteador com **teto de palavras em CI**, e o servidor MCP oficial que devolve 2 tools e um resource de UI | `repositories/threejs/REPORT.md` | pesquisa externa (novo) |

## 2. Documentos do Hub que permanecem na origem (fonte canônica)

| Documento | Bytes | Por que não foi copiado |
|---|---:|---|
| `docs/review/ARCHITECTURE-SECURITY-CROSS-REVIEW.md` | 96 KB | revisão do projeto; pertence a ele |
| `docs/architecture/SECURITY-AND-TRUST-MODEL.md` | 40–42 KB | modelo de segurança do Hub (2 versões) |
| `docs/architecture/PRODUCT-BOUNDARIES-AND-ARCHITECTURE.md` | 36–37 KB | fronteiras (2 versões) |
| `docs/architecture/DATA-STORAGE-AND-PORTABILITY.md` | 25 KB | storage e portabilidade |
| `docs/architecture/CAPABILITY-HOST-AND-DISTRIBUTION-CONTRACT.md` | 25 KB | contrato de distribuição |
| `docs/product/PLATFORM-AND-TECHNOLOGY-DECISION.md` | 26 KB | decisão de stack (1 `ACCEPTED`, 1 `REJECTED`, 1 `DEFERRED`) |
| `docs/DECISION-REGISTER.md` | 4–36 KB | registro de decisões (2 versões divergentes!) |
| `docs/operations/WINDOWS-VALIDATION-AND-BUILD-PLAN.md` | 56 KB | plano |
| `docs/research/LIA-SKILLS-INVENTORY.md` | 37 KB | **fonte canônica das 48 skills** |
| `docs/research/SKILL-LICENSE-AND-PROVENANCE-AUDIT.md` | 36 KB | **fonte canônica de licença** |
| `docs/research/THIRD-PARTY-SKILLS-CATALOG.md` | 34 KB | catálogo de terceiros |
| `docs/research/INTEGRATION-CANDIDATES.md` | 37 KB | candidatos |

## 3. Skills e licença — resumo

Ver `skills/SKILL-LICENSE-CONSOLIDATION.md`. Em uma linha: **47 Skills autorais, 0 com
licença no payload, 5 grupos de terceiros já consumidos com cumprimento parcial**.

## 4. Referências externas já catalogadas pelo Hub

O `INTEGRATION-CANDIDATES.md` e o `THIRD-PARTY-SKILLS-CATALOG.md` já cobrem fontes de
Skills. Antes de pesquisar um repositório de Skills novo, consultar estes dois
documentos (regra de dedup de `governance/RESEARCH-GOVERNANCE.md` §6).

## 5. Gaps E-1…E-9 (estado herdado)

| Gap | Área | Estado em 2026-11-17 |
|---|---|---|
| E-1 | detecção de licença apenas por arquivo na raiz | **aberto** — afeta 47 skills |
| E-2 | perfil de agente Codex não é tipo do modelo | aberto |
| E-3 | skillsets/perfis não modelados | aberto |
| E-4 | manifesto de workflow inexistente | aberto — proposta em `LR-AGENT-002` |
| E-5 | duplicação de Skill não resolvida | aberto — `DR-0007` |
| E-6 | Skills fora de `main` não detectadas pelo catálogo | aberto |
| E-7 | sem validação de segurança de Skill importada | aberto |
| E-8 | proveniência de asset dentro de Skill não modelada | aberto |
| E-9 | ausência de versionamento semântico de Skill | aberto |

Os nove gaps permanecem. Nenhum foi fechado por esta fundação — e não deveriam ser:
fechá-los é implementação no Hub, fora do escopo da ordem de serviço.

---

## 6. Conferência de ponteiros — 2026-11-26

Medição desta sessão (`gh api` na `main`; `audits/RECONCILIACAO-OPERACIONAL-2026-11-26.md` §2.2).
O texto acima é o registro de 2026-11-17.

| Afirmação anterior | Estado hoje |
|---|---|
| "Branches `arena/*` permanecem como registro histórico" | **superada**: `main` @ `8c14ec85` com **202 commits**, **1** branch remota. `docs/BRANCH-AND-RELEASE-FLOW.md` agora exige integração na `main` e **substitui** a regra inicial de "`main` apenas documental"; as quatro `arena/*` foram removidas após `BRANCH-CLEANUP`/snapshot (`docs/operations/BRANCH-CONSOLIDATION-2026-11-26.md`, ZIP 13.462.694 B + bundle, `fsck` e restauração verificados) |
| Tabela §2 (12 linhas): os quatro documentos de `docs/research/` (`LIA-SKILLS-INVENTORY.md`, `SKILL-LICENSE-AND-PROVENANCE-AUDIT.md`, `THIRD-PARTY-SKILLS-CATALOG.md`, `LIA-SKILLS-ROADMAP.md`) | **INTEGRAÇÃO PENDENTE, com dois ponteiros a corrigir**: nenhum dos quatro está na `main` hoje (das 12 linhas de §2, **9** foram conferidas na árvore da `main` e essas não). Eles sobrevivem por SHA em `bd4bfbb9ed8065be1e571940926d293689985682`, ponta da `arena/1a7ed773-lia-agenthub`, medidos nesta sessão em 37.825 / 37.125 / 34.294 / 21.216 B — esse é o endereço que esta base deve usar, e não a branch removida. Quem procurava `catalog/*.records.json`, `Lia-AgentHub:catalog/sources.json` ou `Lia-AgentHub:tools/build-catalog-records.py` por commit **não acha**: não estão na `main` (404) nem nesse commit (26 blobs, nenhum `catalog/`); a única via declarada é o ZIP/bundle de `docs/operations/BRANCH-CONSOLIDATION-2026-11-26.md` |
| "`DECISION-REGISTER.md` … versão dupla divergente" | **ENTREGA CONCLUÍDA**: `docs/DECISION-REGISTER.md` (38.258 B) existe uma única vez na `main` |
| "o payload de skills não está no Hub" | confirmado por contagem: **0** `SKILL.md`, **0** `LICENSE` na `main` |
| (novo) contratos publicados | a `main` traz `docs/architecture/CAPABILITY-INVENTORY-CONTRACT.md` (`inventoryVersion: 1`; `revision` = "mesmo valor e digest diferente é conflito"; `complete` = "omissões nunca apagam registros"), `SUPERVISED-EXECUTION-V1.md` + `docs/schemas/supervised-execution-v1.schema.json`, `docs/examples/**` (incl. `intake/demo-conflict-same-revision.json`), `INVENTORY-INTAKE.md`, `CENTRAL-CAPABILITY-GOVERNANCE.md`. **Leitura pendente da base**: nada aqui foi comparado com `LR-MCP-004`/`LR-AGENT-019` ainda |
| `docs/DECISION-REGISTER.md` e o registro de integração | a seção *Referências* do registro cita `docs/research/INTEGRATION-CANDIDATES.md` nomeando **MCPVault e ai-memory** como evidência externa do Hub — e registra "Nenhuma decisão foi promovida nesta rodada". É o gancho do `LR-CMP-006` §5.1, não uma recomendação desta base |
| piloto do Project no Hub | **VALIDAÇÃO EXECUTADA POR ELES, NÃO POR NÓS**: 28 Skills materializadas, verificador recusando Skill sem `SKILL.md`, 28 pins / 7 testes / 88 subtestes verdes em checkout Windows `J:/Lia/migration/agent-hub/project-pilot-3153c8b` @ `807c0b1`; corte remoto pendente; 23 de 51 Skills fora do corte por origem/licença/escopo (`docs/operations/LIA-PROJECT-PILOT-HANDOFF.md`) |

## 7. Handoff — a Skill que contém o contrato, e a aprovação por projeto (2026-11-27)

Pesquisa: `LR-FORGE-025` (`repositories/still2rig-psd/REPORT.md`) — `.agents/skills/still2rig-psd/SKILL.md`
(462 linhas) + `AGENTS.md` (99 linhas, 30 regras) + `.codex/config.toml` do projeto, **todos lidos no arquivo**.

| Item | O que o objeto faz | O que isso muda de discussão no Hub |
|---|---|---|
| `description` da Skill com **cláusula de não-uso** | *"Use for Still2Rig PSD conversion, repair, import, or QA requests; do not use for unrelated PSD editing or general browser automation."* | as Skills de produto da Lia não definem quando **não** devem ser chamadas; é texto de frontmatter, custo zero, e é o que o `LR-CMP-004` não mede |
| a Skill carrega os **números** | tolerância de registro 8 px, 34 camadas / 4 obrigatórias, orçamento de 7–8 gerações com recusa na 13ª, "nunca afrouxe um limiar para forçar um import" | o `SKILL-WORKFLOW-MANIFEST` (`LR-AGENT-009`) diz que a Skill **aponta** e o documento manda. Este caso é o contra-exemplo honesto: quando a Skill contém o limite, ela é verificável e o repo tem que manter os dois em sincronia — e aqui há **teste cobrindo a Skill** (a suíte do autor a lê) |
| MCP registrado **por projeto** | `.codex/config.toml`: `mcp_servers.colab-mcp` com `command = "scripts/start-colab-mcp.sh"`, `tool_timeout_sec = 3660`, `default_tools_approval_mode = "prompt"`, `required = false`, e a regra explícita de não tocar no `~/.codex/config.toml` do usuário | argumento concreto e lido em produção alheia para as `DR-0011`/`DR-0012` (`PENDING` desde 2026-11-20): servidor MCP com **zero** ferramentas de escrita no mundo, timeout maior que o trabalho, `required: false` para não quebrar quem não tem Colab |
| segredo tratado como segredo dentro do produto | URL do runtime com token descrita como segredo nos docs; `0o600` + `wx`; asserção de que o token não aparece na UI | é o par do `LR-SEC-001`; nada no Hub hoje **testa** ausência de segredo em superfície de texto |
| versão pinada por **privacidade**, não por reprodutibilidade | `@mediapipe/tasks-vision` preso em 0.10.21 com o motivo no `docs/security.md`: versões novas (inclusive a 1.0.1) *"introduce external metrics reporting"* + "Nenhum CDN é usado" | o `data/external/pinned-targets.tsv` tem 10 colunas e **nenhuma de motivo** (conferido no cabeçalho em 2026-11-27) — é o gap `E-9` (versionamento semântico) visto pelo outro lado: a casa registra *qual* versão, nunca *por que* ela não pode subir |
| Skill escrita **para** o agente, com números dentro | a `SKILL.md` de 462 linhas embute tolerância de registro (8 px), o contrato de 34 camadas e o teto de 12 chamadas, e o `AGENTS.md` proíbe afrouxar qualquer um deles para passar no portão | `E-4` pedia um manifesto de workflow; `LR-AGENT-009` respondeu com `SKILL-WORKFLOW-MANIFEST.md` (§7: consumidores declaram faixa, o catálogo recusa ambiguidade). Este objeto é um caso externo vivo da mesma regra — com a diferença de que aqui a Skill e o código **têm de** bater, porque há teste cobrindo os dois |
| aviso de licença **dentro do payload — e só ele** | o `LICENSE.txt` do terceiro redistribuído mora em `webui/third-party/`, ao lado do código que ele cobre | é a "correção mínima" que `SKILL-LICENSE-CONSOLIDATION.md` §4 pede ao Hub (o aviso viaja dentro da própria pasta), e o espelho exato do achado do `governance/LICENSE-AND-PROVENANCE-POLICY.md:120`: lá o `## Origem` aponta o commit mas o texto MIT fica na raiz do repo; aqui o texto viaja mas **nenhum** registro aponta o commit de origem nem o que mudou. O `UPSTREAM.md` obrigatório "se de terceiro" (`LR-AGENT-009` §4) fecha os dois lados, e este objeto é o caso medido que justifica a regra |

Ressalva que o Hub deve registrar junto: o objeto é `v0.1 alpha`, um mantenedor, sem CI, e redistribui um
arquivo de terceiro modificado sem registrar o commit de origem (`rigger.js`, 246 linhas em 31 hunks contra o
upstream). Nada disso recomenda integração; recomenda leitura da Skill e do `AGENTS.md` como forma.

## 8. Handoff — o que a rodada three.js traz para o Hub (2026-11-28)

Quatro fatos novos, todos medidos em `LR-STUDIO-013`, mais a pergunta que cada um abre:

| Fato | Onde | Pergunta para o Hub |
|---|---|---|
| O three.js publica `llms.txt` (274 B) apontando para `docs/llms.txt` (5.404 B) e `docs/llms-full.txt` (378.970 B), e os três são **saída de `utils/llms/build.js`**, reproduzidos byte a byte aqui | §3, §7 (T4) | o Hub tem Skills em `projects/lia-agent-hub/skills/` **sem** nenhum material derivado para agente versionado — faz sentido um `build-agent-docs` ou isso é prematuro com 16 Skills? |
| O `img2threejs` v2.0.1 tem `scripts/ci/skill-budget.json` = `{max_words: 4300, baseline_words: 4102}` e o `SKILL.md` enviado está em **4.234 palavras** (98,5% do teto) | §8.4 | o catálogo do Hub não tem **orçamento de contexto por Skill**. Um ratchet com baseline declarada custa ~40 linhas de Python e é verificável em CI |
| O mesmo repo declara o `SKILL.md` como *"the always-loaded router"* com uma linha por regra e o contrato no `grimoire/` (31 `.md`, 36.454 palavras ≈ 8,6× o roteador) | §8.4 | confirma a regra do manifesto (`LR-AGENT-009` §4: "não substitui o texto, não duplica o texto") com um caso de 22.023 estrelas — e dá a proporção empirical de 1:8,6 entre roteador e contrato |
| O servidor MCP oficial de three.js (`@modelcontextprotocol/server-threejs@2.0.4`) expõe **2 tools** — `show_threejs_scene` (`{code, height}`, com `default` no schema) e `learn_threejs` (2.849 caracteres de doc, entrada vazia) — e **1 resource** `ui://threejs/mcp-app.html` com `mimeType: text/html;profile=mcp-app` | §8.1 | **MCP Apps** é um resource de UI, não um tool de texto: o panorama em `cross-project/mcp/MCP-LANDSCAPE.md` não tinha essa categoria, e `DR-0011` (campos de catalogação de servidor MCP) não prevê `resources` nem perfis de MIME de UI |

Detalhe de versionamento que vale como regra de catálogo: o `learn_threejs` escreve *"Three.js library (r181)"* e o pacote depende de `three ^0.181.0`, que resolve no máximo `0.181.x` — enquanto o three.js está em r187. **Um número de versão dentro de uma Skill/documento de agente só é honesto se o autor declarar como ele é atualizado**; o `img2threejs` declara (`version:` no frontmatter + CHANGELOG + badge), o exemplo oficial não. É o contra-ponto exato ao `LR-FORGE-025` §13, e os dois entram na mesma discussão de `LR-AGENT-009`.

Nada aqui muda `DR-0011`/`DR-0012` (`PENDING`, Data 2026-11-17): a rodada fornece material, não decide. A instalação de MCP continua não-automática por regra da casa (`cross-project/mcp/MCP-LANDSCAPE.md` §5).

## 9. Handoff — recuperação interna (R33) e o estado de cada peça (R34, 2026-11-29)

A rodada 33 mediu **47** componentes primeiro-party na matriz (`audits/INTERNAL-RECOVERY-2026-11-28.md` §4 e
`data/inventory/internal-components-2026-11-28.tsv`), e a rodada 34 abriu uma linha por componente em
`data/inventory/internal-recovery-tracking-2026-11-29.tsv` com cinco estados separados — **pesquisa · recomendação · decisão de adoção ·
implementação · validação real**. A regra da casa vale: a pesquisa mede e recomenda, **não decide**
(`MISSION.md` §3), e nada aqui foi executado.

| Linha | Recomendação | Estado em 2026-11-29 (medido) |
|---|---|---|
| `H-B3` verificador de proveniência (o gate do **E-7**) | **reutilizar** — não há nada a escrever | **EM DECISÃO**: `gh api repos/BloomRX/Lia-AgentHub/pulls` → **PR #1 `open`**, head `a4bbb4749c`, 3 commits / 3 arquivos; `main` parada em `8c14ec85a7`. Diferença atual: `adapters/packager.py` 14.620 → **18.644 B** e `tests/security/test_integrity_and_packages.py` 7.942 → **10.500 B** |
| `H-B1` a Skill `alethe` v19 | **reutilizar** como pacote de origem | **NÃO INICIADA** no Hub; o pacote existe e está na `main` do **Desktop** (23 arquivos / 1.450.260 B, `SKILL.md` 21.461 B com `metadata.version: "19"`) |
| `H-B2` as 21 Skills do Desktop (18 `lia-*` de processo) | **reutilizar** por descoberta progressiva, sem mover arquivos | **NÃO INICIADA**; só 1 das 21 tem `LICENSE` (`alethe/LICENSE`, 1.069 B) — redistribuir as outras 20 é pergunta de licença, não de código |
| `H-B4` política de execução segura («nunca faz») | **adaptar** do `3d-sprite/tools` | **EQUIVALENTE PRESENTE** no Desktop (o `test_project_cli.py` da pasta tools, 24.928 B) — é o fork do DevKit, não uma política do Hub |
| `H-B5` piloto de Skills do Project | **reutilizar** o desenho de evidência | **PRESENTE**: `docs/operations/LIA-PROJECT-PILOT-HANDOFF.md` (1.358 B) + `evidence/block1-probe-{after,before}.json` (373 / 515 B) na branch `a4bbb4749c` |

Rodada 04 põe na mesa do Hub o `RTK` com **−93,3% / −71,0%** de tokens locais de conteúdo e **48/48
evidências** por corpus, mas com uma falha própria documentada: *perdeu um aviso novo em 4 dos casos*. Isso
não muda o `E-7`: o gate de proveniência continua a um merge, e um resultado que descarta avisos é
justamente o que o verificador existe para pegar. O `PR #2` (`head 67408b8bc6`, o README de catálogo) está
`open` na mesma fila.

**Guarda `DR-0024` — consolidação funcional, não fragmentação.** Esta seção tem **10** linhas com o `Agent Hub` como destino (4 delas marcadas transversais: uma implementação, vários consumidores), distribuídas por família em: Infraestrutura transversal 8 · acervo de decisão 1 · acervo de pesquisa 1. Provedores, backends e catálogo são camadas compartilhadas: o Hub não ganha um serviço por repositório de origem. Nenhum item proposto aqui cria módulo, app, serviço ou UI novo — os repositórios de origem (`3d-create`, `3d-sprite`, `ChibiCreate`, `animations-free`, `ComfyUI_Colab`) são **origem tecnológica, não fronteira arquitetural**, e projeto de jogo (`ProjectRacers`, `waifus`, `maidcafe`) é consumidor e ambiente de validação, nunca módulo. Releitura linha a linha em `data/inventory/internal-consolidation-map-2026-11-29.tsv` · política em `MISSION.md` §4.1 · decisão em `decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md`.

## Atualização de transferência · 2026-12-10

[Plano por produto](../../audits/TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) e [matriz](../../ecosystem/CROSS-PROJECT-CAPABILITIES.md#5-reconciliação-de-2026-12-10). O gate se aplica às condições, revisão e ambiente da sua evidência.

## Pacote de transferência · 2026-12-11

[Seção Agent Hub do pacote](../../audits/TRANSFER-PACKAGE-2026-12-11.md#2-agent-hub-m3-envelope-folga-limite-por-item-e-seleção-de-contexto): O problema histórico de folga foi resolvido na PR #13. `discoverBatch` publica limites para a leitura de clientes. A M3 integrou também o envelope com sinais críticos, a seleção em lote e as sondas de diagnóstico. [Medição](https://github.com/BloomRX/Lia-AgentHub/blob/0c9dd3ab92e8aee0d31cc30a162bbdddcad79217/docs/operations/M3-OTIMIZACOES-MEDICAO.md).

## Transferência Meng To · 2026-12-11

Leitura seletiva com preservação de sinais críticos, proveniência e licença. [Complemento aos mantenedores](../../audits/TRANSFER-PACKAGE-2026-12-11.md#5-complemento-meng-to--autoria-de-ambientes) · [Auditoria LR-FORGE-055](../../repositories/mengto-skills/REPORT.md).

## Transferência MotionScript · 2026-12-11

Selecionar eventos e alertas de clipes autorizados por hash, versão da regra e perfil. Tokens offline ficam `not_reported`. [Handoff LR-FORGE-056/057](../../audits/TRANSFER-PACKAGE-2026-12-11.md#6-complemento-motionscript).

## Free Game Assets · 2026-12-11

Curadoria candidata dos contratos e referências das APIs, com recuperação seletiva e permissões distintas para consulta, aquisição e importação. [Ficha LR-FORGE-058](../../repositories/free-game-assets/REPORT.md).

## LR-CMP-010 · radar dirigido 18/12

Manifesto, direitos, permissão e proveniência do job criativo nos contratos existentes. [Radar e critérios de transferência](../../cross-project/gamedev/RADAR-X-2026-12-18.md)
