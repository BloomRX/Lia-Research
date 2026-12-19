# Índice — Lia Studio

---


> **Reauditoria de 2026-11-20.** Todo relatório externo listado aqui foi reavaliado
> nesta data (versão anterior, versão atual, mudanças, testes e conclusão). O detalhe
> está na seção `Reauditoria 2026-11-20` de cada `repositories/*/REPORT.md`;
> resumo por objeto em `audits/REAUDIT-2026-11-20.md`.

## 1. Pesquisa consolidada no Lia-Research

| ID | Tema | Relatório principal | Origem |
|---|---|---|---|
| `LR-CMP-007` | Coordenação de agentes e evidências no Studio | [Comparação UE 5.9](../../comparisons/UE59-AGENT-SWARM.md) | revisão estática e relato da Epic |
| `LR-STUDIO-001` | IDE Rust/Tauri como referência | `repositories/openidea/REPORT.md` | pesquisa externa (novo) |
| `LR-STUDIO-002` | 49 agentes / 75 skills de gamedev, escada de design | `repositories/claude-code-game-studios/REPORT.md` | pesquisa externa (novo) |
| `LR-STUDIO-003` | ReScript (avaliação de stack) | `repositories/rescript-lang/REPORT.md` | pesquisa externa (novo) |
| `LR-LIC-005` | Licenças prontas: aviso MIT dentro do payload de Skill, marca de terceiros | `cross-project/licensing/READY-TO-USE-LICENSES.md` | derivado de 18 relatórios |
| `LR-STUDIO-004` | 17 apps criativos em Rust: barramento único de comandos e superfície de agente | `repositories/artcraft/REPORT.md` | pesquisa externa (novo) |
| `LR-STUDIO-005` | Framework C#/Vulkan (BRUTAL): “framework, não engine”, `LICENSES/` por pacote, política de IA em PR | `repositories/brutal/REPORT.md` | pesquisa externa (novo) |
| `LR-SEC-007` | Checklist de auditoria para app desktop e IPC local | `repositories/cloudflare-security-audit-skill/REPORT.md` | pesquisa externa (novo) |
| `LR-AGENT-010` | Skills de edição de foto/PDF sem gerador de imagem | `cross-project/agents/ARTCRAFT-SKILL-PACK.md` | derivado de `LR-STUDIO-004` |
| `LR-FORGE-004` | VFX 2D / animação pixel art | `repositories/pixelfx/REPORT.md` | pesquisa externa (novo) |
| `LR-STUDIO-006` | 79 Skills de game dev + roteador; regras de autoria e pipeline de asset | `repositories/awesome-gamedev-agent-skills/REPORT.md` | pesquisa externa (novo, 2026-11-20) |
| `LR-STUDIO-007` | Criação de personagens: silhueta antes do 3D (visão geral) | `cross-project/character-creation/CHARACTER-CREATION-RESEARCH.md` | pedido do Forge 2.0 (2026-11-20) |
| `LR-STUDIO-008` | Silhueta, linguagem de forma e avaliação | `cross-project/character-creation/SILHOUETTE-FIRST-DESIGN-RESEARCH.md` | derivado de `LR-STUDIO-007` |
| `LR-STUDIO-009` | Character sheet e consistência entre vistas | `cross-project/character-creation/CHARACTER-SHEET-CONSISTENCY.md` | derivado de `LR-STUDIO-007` |
| `LR-UI-003` | Molde de skill de design | `repositories/ai-design-skills/REPORT.md` | pesquisa externa (novo) |
| `LR-LIC-001` | Licença e proveniência de Skills | `projects/lia-agent-hub/skills/SKILL-LICENSE-CONSOLIDATION.md` | `SKILL-LICENSE-AND-PROVENANCE-AUDIT.md` + `docs/licenses/` |
| `LR-SEC-002` | Segurança de runtime de agente | `cross-project/agents/AGENT-RUNTIME-SECURITY.md` | `ARENA-RUNTIME-SECURITY-AUDIT.md` |
| `LR-VEC-001` | PerfectVector (serviço): por que vetorização paga não entra no editor — sem CORS, chave não vai ao usuário, SVG só, resultado expira em 24 h | `repositories/perfectvector/REPORT.md` | triagem dirigida (2026-11-26) |
| `LR-FORGE-025` | Como um preview local se comporta: 127.0.0.1, 16 KiB, sem CORS, locação de 1,5 s, nada em disco | `repositories/still2rig-psd/REPORT.md` §9 | pesquisa externa (novo) |
| `LR-STUDIO-013` | three.js r187: o `llms.txt` de primeira mão, 836 páginas de API em Markdown reproduzíveis byte a byte, o piso real de bundle (124 KB gzip) e o inventário de Skills/MCP | `repositories/threejs/REPORT.md` | pesquisa externa (novo) |

## 2. Pesquisa existente mantida na origem

| Documento | Bytes | Branch | Motivo |
|---|---:|---|---|
| `docs/research/STUDIO-FORGE-INTEGRATION-AUDIT.md` | 179 KB | sessão | fronteira de dois projetos; pertence a eles |
| `docs/research/ARENA-ENGINE-INTEGRATION-AUDIT.md` | 79 KB | sessão | auditoria de código |
| `docs/research/ARENA-SKILLS-MCP-AGENT-TOOLS-RESEARCH.md` | 68 KB | sessão | pesquisa ampla; resumida em `LR-AGENT-006` |
| `docs/research/ARENA-UIUX-AUDIT.md` | 50 KB | sessão | UX do produto |
| `docs/research/AGENT-ARCHITECTURE-RESEARCH.md` | 42 KB | sessão | 21× `ADAPTAR`, 1× `ADOTAR` — resumido |
| `docs/research/ARENA-RUNTIME-SECURITY-AUDIT.md` | 42 KB | sessão | resumido em `LR-SEC-002` |
| `docs/research/ARENA-GAMEPLAY-QA-AUDIT.md` | 35 KB | sessão | gameplay |
| `docs/research/BRANCH-ARQUITETURA-ANTIGA-2026-10-18.md` | 32 KB | sessão | **histórico** — preservar como `HISTORICAL` |
| `docs/PLANO-TECNICO-AJUSTES-E-EVOLUCAO-LIA-STUDIO.md` | 55 KB | sessão | plano |
| `docs/architecture/LIA-STUDIO-ARCHITECTURE-DECISIONS.md` | 22 KB | sessão | decisão do projeto (C1–C10, 2 `PENDENTE`) |
| `planejamento/visao-produto-fluxo-e-plano-de-entregas.md` | 28 KB | sessão | plano de produto |
| `docs/plans/LIA-STUDIO-IMPLEMENTATION-ROADMAP.md` | 22 KB | sessão | roadmap |

## 3. Skills do projeto (16) — ver `LIA-SKILLS-INVENTORY.md`

Todas sem licença no payload. 12 com seção `## Origem` (bom), mas aviso MIT fora do pacote.

## 4. Licenças preservadas no Studio

| Arquivo | Licença |
|---|---|
| `docs/licenses/CLAUDE-CODE-GAME-STUDIOS-MIT.txt` | MIT |
| `docs/licenses/MR-MAK-WORKSPACE-MIT.txt` | MIT |

## 5. Lacunas

| Lacuna | Situação |
|---|---|
| ZIP de 9,9 MB de terceiros versionado | proveniência **estabelecida** por reconstrução: é o pacote das tags v0.4.14→v0.5.0 (764 arquivos). Resta gravar tag + `sha256` no aviso de terceiros e decidir quando reempacotar (`DR-0004`, `LR-STUDIO-012` §7) |
| coordenação de vários agentes no Studio | o formato de handoff por arquivo (objetivo, estado, decisões e motivos, arquivos, passos) está auditado em `LR-STUDIO-012` §2 — ainda sem implementação |
| `img2threejs` (Apache-2.0) | lido na origem em 2026-11-22: `LICENSE` presente, nenhum `NOTICE` no upstream; o vendoring do mr-mak rompeu o campo `version:` (`LR-STUDIO-012` §13) |
| 9 dos 10 MCPs/apps de three.js do inventário não foram executados (só o exemplo oficial do MCP Apps rodou; entre Skills, apenas o `img2threejs`) | `NOT_RUN` — declarado em `LR-STUDIO-013` §14.5; é a diferença entre "existe" e "o que ele expõe" |
| Triagem OpenDots/OpenBot nunca concluída | `PENDENTE` desde 2026-10-17 |
| 16 skills sem licença | bloqueia distribuição |
| Fronteira Studio↔Forge com dois documentos concorrentes | `CONFLICTING` |

---

## 6. Conferência de ponteiros — 2026-11-26

Medição desta sessão (`gh api` na `main`; `audits/RECONCILIACAO-OPERACIONAL-2026-11-26.md` §2.3).
O texto acima é o registro de 2026-11-17/2026-11-20.

| Afirmação anterior | Estado hoje |
|---|---|
| §2 "12 documentos mantidos na origem" | **ENTREGA CONCLUÍDA**: os 12 estão na `main`; sete deles **recuperados** exatamente para os caminhos originais sem alterar os bytes dos blobs (`docs/BRANCH-CLEANUP-2026-11-26.md`) |
| "`docs/INDICE-DOCUMENTOS.md` … 2 versões divergentes"; "`planejamento/*` `CONFLICTING` de tamanho" | **fechados**: um `docs/INDICE-DOCUMENTOS.md` (3.730 B) e cinco arquivos em `docs/planejamento/`, cada um uma vez |
| "Sem `LICENSE` no payload do Studio" | **superada**: `LICENSE` na raiz = **MIT**, "Copyright (c) 2026 BloomRX e colaboradores da Lia Studio", 1.539 B |
| "16 skills no payload" | **0** `SKILL.md` na `main` (só `.agents/skills/README.md`); a autoria migrou para o Agent Hub — `docs/windows-evidence/HUB-SKILLS-FOLLOWUP.md`: "O Studio não restaura a autoria dessas Skills: o Agent Hub as gerencia" |
| "`docs/MULTI-AGENT`, fronteira com o Forge" | o registro de limpeza **deixa de afirmar** que o contrato Forge não foi publicado; a limitação atual é "a integração ainda não validada do editor com esse contrato e com o runtime Lia" → contrato: **entregue**; integração: **VALIDAÇÃO NÃO EXECUTADA** |
| ZIP de terceiros | tamanho versionado real: `docs/Mr-Mak-Skills-Free.zip` **3.352.656 B** (`docs/pacote-agentes.zip` 15.652 B); o "9,9 MB" dos nossos textos é o **extraído**, unidade que `DR-0004` já explicita junto de tag + `sha256` |
| validação da integração | **executada pelo Studio, não por nós**: Linux 2026-11-26 com `verify_alpha.py --part 1..10` verdes (314 testes + 8 pulados), `test_project_cli.py -q` 21, `test_creation.py -q` 23, servidor em `127.0.0.1` com 4 HTTP 200. Os 8 pulados são 7 de Windows Job Objects + 1 de Godot real no Windows |
| evidência Windows | **VALIDAÇÃO ABERTA**: `docs/windows-evidence/windows-check-20261126T004322Z-a4f81556.json` com partes 1-6 e 8 PASS e **7, 9 e 10 FAIL** (`godot/unreal/unity_on_path: false`; 7 chaves `not_tested`; sem logs brutos; sem dados de projeto). O run anterior (`09ce703d`) tinha FAIL em 3, 6, 7, 9, 10. Causa de FAIL **não** é atribuível pelo código de saída, e "nenhum resultado Linux substitui reteste Windows" |

## 7. Handoff — vetorização de ativos (2026-11-26)

Pesquisa: `LR-VEC-001` (`repositories/perfectvector/REPORT.md`). Para o Studio o serviço é
**referência de processo**, não integração — com um fato técnico que encerra a hipótese de "chamar de
qualquer jeito": a API não envia cabeçalhos CORS, então uma página web **não pode** chamá-la, e chave
em página pública seria exposta — o próprio fornecedor escreve "an API key in a web page would be public".

Cinco padrões do PerfectVector que valem copiar para o Studio, sem contratar nada:

| Padrão | Onde eles o implementam | O que significa no Studio |
|---|---|---|
| preview barato, cobrança por **resultado entregue** | "1 credit per delivered SVG"; falha e timeout custam 0 | nenhuma ação de editor deve "custar" antes de produzir um artefato |
| preço avisado **antes** de executar | `X-Credits-Would-Charge` no `POST` | mostrar o custo (tempo, rede, créditos de terceiros) na UI antes da operação |
| consentimento memorizado como escolha do **usuário** | "Yes, always" salvo na conta, não no app | preferências de automação pertencem ao perfil, e não ao cliente MCP/assistente |
| limites auto-descritos | `GET /v1/account` devolve saldo, preços e os 5 limites da tabela `LR-VEC-001` §2.2 num corpo só | o app deveria poder perguntar "o que este serviço aceita?" em vez de codar o limite |
| **não** fazer: link temporário como entrega | download por URL válida 24 h, que é segredo de portador e sobrevive à desconexão | o Studio serve o arquivo **do projeto do usuário**, nunca um segredo com validade |

A cadeia de vetorização do Studio continua local; a medição da alternativa aberta (VTracer 0.6.15, MIT)
está em `LR-VEC-001` §8 e mostra o que verificar depois de qualquer vetorização automática: cor exata
dos `fill` (o branco `#FFFFFF` medido virou `#FEFDFD` em 512 px e `#FCECE7` em 64 px), traço fino, e a
ausência de `viewBox`/grupos/nomes no SVG resultante.

## 8. Handoff — o preview local como contra-exemplo positivo (2026-11-27)

Pesquisa: `LR-FORGE-025` (`repositories/still2rig-psd/REPORT.md`) §9 — o `webui` do `shinshin86/still2rig-psd`
(vite + TS, 11.303 linhas de código, **não executado nesta sessão**). É o par positivo do que a casa registrou
no `LR-VEC-001` §7: lá o segredo de portador é um link que expira em 24 h; aqui nada precisa expirar porque
nada sai da máquina.

| Comportamento lido no código do `still2rig-psd` | Onde está | O que isso conversa com a base |
|---|---|---|
| servidor em `127.0.0.1`, **sem** CORS habilitado, e o documento diz que o bind é permanente (*"continues to bind to `127.0.0.1`; do not expose it to a network"*) | `docs/security.md:13,75,82` | é a mesma asserção que a base exigiu verificada, não presumida, no `LR-MCP-005`: "não tem telemetria, não abre porta e não faz chamada de rede — **verificado**, não presumido" (`repositories/mcpvault/REPORT.md` §9) |
| serve **só** `.psd` regular descoberto sob os diretórios de saída ignorados; não segue symlink desses diretórios; a página de stream só lê um PSD gerado pelo seu id opaco e a URL nunca contém caminho absoluto | `docs/security.md:13-16,63-67` + `docs/architecture.md` ("Paths stored in committed templates are relative") | o padrão de fronteira que `LR-CMP-006` propôs para o Studio: seleção explícita por pasta/arquivo guardada como permissão do usuário, e nunca "descobrir o vault sozinho" |
| `POST /api/live/state`: corpo ≤ 16 KiB, mesma origem exigida, header dedicado `X-Still2Rig-Action`, arrays de imagem/áudio/vídeo/landmarks **recusados**, teto de ~30 atualizações/s, locação por origem de 1,5 s | `webui/server/live-relay.mjs`, lido em `LR-FORGE-025` §9 | um formato de "estado transitório de sessão" que não precisa de persistência nenhuma — o oposto de um cache com validade, e por isso não cria as perguntas que `DR-0009` (retenção de log) tem de responder |
| quadros de câmera processados em worker dedicado no navegador, *"neither saved nor transmitted"*; áudio só após botão e permissão; **nenhum** quadro ou estado de stream escrito em disco | `docs/security.md:76-84` | é a resposta local para a câmera que `DR-0010` mantém `PENDING`: o medo de "mandar a câmera para a nuvem" desaparece quando o único servidor é o `127.0.0.1` |
| `0o600` + flag `wx` no token do bridge, e asserção de que o segredo **não aparece na UI** (`assert(text.includes(secret) === false)`) | `src/colab.mjs:10`, `webui/server/expression-remote.mjs:26,36`, `webui/scripts/expression-remote-qa.mjs:48-52` | o `LR-SEC-005` (permissão por execução) propõe Grant/Lease/AuditRecord; aqui existe a parte que falta em propostas assim: um **teste** que verifica a ausência do segredo na tela |
| redistribui o runtime de terceiro **com o `LICENSE` dentro da própria pasta do payload** (`webui/third-party/Anime2.5DRig-LICENSE.txt`) | `NOTICE.md` + árvore | é exatamente a "correção mínima" que `SKILL-LICENSE-CONSOLIDATION.md` §4 pede ao Hub (o aviso viaja com o payload) — o que falta no caso deles é o link ao commit, que é o que o `## Origem` do Studio fornece |

**Fica como pergunta de produto, não como conclusão:** nada nesta base documenta como o `webui` do Studio
serve arquivos hoje, então a tabela acima é material de comparação, não auditoria. O único ponto que a base
pode afirmar sem abrir o Studio é o método: uma alegação de privacidade local precisa de verificação por
código e por teste (`LR-MCP-005` §9, `LR-FORGE-024` C1), e os dois objetos desta rodada fazem as duas coisas.

## 9. Handoff — three.js como superfície de agente (2026-11-28)

Vem de `LR-STUDIO-013`, e a ordem dos méritos aí é inversa à esperada: o que vale ler
não é a biblioteca (MIT, zero dependências de execução, `build/` reproduzível byte a byte —
difícil de objetar por esse lado), é **como ela se apresenta a um agente**.

Três peças concretas para o `webui` do Studio:

1. **A pergunta é de piso, não de licença.** O hello-world medido pelo próprio portão de
   tree-shaking do three.js custa **124.494 B gzip** contra 783.569 B do bundle completo
   minificado — a árvore de grafo de cena não encolhe. Um preview embutido precisa aceitar
   isso ou escolher outro caminho, e essa é uma conta de produto, não de arquitetura.
2. **A doc que o agente lê é artefato gerado, com portão.** O three.js gera
   `docs/llms.txt`, `llms-full.txt` e 836 `.md` a partir do JSDoc/HTML e **bloqueia edição
   humana** dos diretórios gerados por workflow (`Protected Folders Check`). Esta base já tem
   o gerador (`tools/build_catalog.py`) e a comparação com o gerado (`check_catalog_sync`);
   falta o portão de que ninguém edita o derivado à mão. A pergunta de viabilidade é quanto do
   `webui` do Studio é derivado — se nada for, não há nada a proteger.
3. **`three/addons/` e o import map são o contrato que os modelos erram.** O `llms.txt` do
   three.js abre negando o `<script src="…/r128/three.min.js">`, e o `threejs-scene-setup` do
   `LR-STUDIO-006` ensina o mesmo. Se o Studio gerar código de visualização, isso é a primeira
   linha do material de instrução; a segunda é que `WebGPURenderer` **não** vem de `three`
   (medido: `undefined` no entry WebGL) — só de `three/webgpu`.

Fora disto, a rodada não decidiu nada sobre o Studio: adoção de dependência é do responsável
do projeto (`MISSION.md` §3).

## 10. Handoff — recuperação interna (R33) e o estado de cada peça (R34, 2026-11-29)

A rodada 33 mediu **47** componentes primeiro-party na matriz (`audits/INTERNAL-RECOVERY-2026-11-28.md` §4 e
`data/inventory/internal-components-2026-11-28.tsv`), e a rodada 34 abriu uma linha por componente em
`data/inventory/internal-recovery-tracking-2026-11-29.tsv` com cinco estados separados — **pesquisa · recomendação · decisão de adoção ·
implementação · validação real**. A regra da casa vale: a pesquisa mede e recomenda, **não decide**
(`MISSION.md` §3), e nada aqui foi executado.

**A linha que se moveu sozinha.** O `S-C1` (contrato de animação + CI + verificador + fixtures, que a
rodada 33 achou só na branch `feat/forge-v1-json-workspace-20261126`) foi **mesclado**: a `main` foi de
`0e7b994919` (210 blobs / 6.079.814 B) para **`6ef8f4cb1c` (222 / 6.158.259 B)** com o commit
«Merge pull request #2», e `compare/main...feat` devolve `behind` 1 — não sobra nada na branch.

| O que entrou na `main` (medido por `compare/0e7b9949…→6ef8f4cb…`: 26 commits, 25 arquivos, 12 `added`) | Valor |
|---|---|
| `.github/workflows/forge-v1-contract.yml` | 1.326 B — o CI do contrato, que a R33 registrou como "só na branch" |
| `docs/ANIMATION-AUTHORING-V1.md` | 11.045 B, `modified` (118 linhas de diff no intervalo: o documento evoluiu no caminho) |
| `tests/fixtures/forge-v1-official/{concordancia,curiosidade,negacao,ocioso,saudacao}.json` | 5 fixtures ~1.960 B cada — **o molde de fixture que a pesquisa pode copiar** |
| `tools/verify_forge_v1_electron.cjs` | novo; o cabeçalho diz «Gate em Windows com navegador e compositor reais, sem dependências do Studio» |
| `tests/test_forge_animation.py` (+197) · `tests/test_forge_animation_webview.mjs` (+139) · `verify_alpha.py` (`modified` +3) | duas suítes que a R33 não conhecia |

Estado na régua: implementação **na `main`**; validação real **`REPORTED`** (o gate é de Windows/Electron;
nada foi executado neste sandbox — 0 linhas em `data/testing/test-log.tsv` para primeiro-party). Restam no
estudo: `S-C2` (motor procedural + preflight), `S-C3` (bancada de avaliação), `S-C4` (receita com ADR) e
`S-C5` (os 7 `docs/AI-*.md`, 49.870 B, presentes na `main`) — os quatro em **AGUARDANDO**.

A Rodada 04 alega **1.664 casos estruturais, 128 reparos e 520 verificações Godot headless** e pede runtime
+ playtest humano. Registro honesto: o gate que agora é da `main` cobre JSON/WebView, **não** o motor — os
dois lados não se substituem.

**Guarda `DR-0024` — consolidação funcional, não fragmentação.** Esta seção tem **16** linhas com o `Studio` como destino (12 delas marcadas transversais: uma implementação, vários consumidores), distribuídas por família em: Infraestrutura transversal 8 · Produção 2D 4 · Produção 3D 2 · Animação e movimento 1 · acervo de decisão 1. O `S-C1` mesclado é o modelo a seguir: dois produtos, **um** contrato de animação — não dois formatos concorrentes. Nenhum item proposto aqui cria módulo, app, serviço ou UI novo — os repositórios de origem (`3d-create`, `3d-sprite`, `ChibiCreate`, `animations-free`, `ComfyUI_Colab`) são **origem tecnológica, não fronteira arquitetural**, e projeto de jogo (`ProjectRacers`, `waifus`, `maidcafe`) é consumidor e ambiente de validação, nunca módulo. Releitura linha a linha em `data/inventory/internal-consolidation-map-2026-11-29.tsv` · política em `MISSION.md` §4.1 · decisão em `decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md`.

## Atualização de transferência · 2026-12-10

[Plano por produto](../../audits/TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) e [matriz](../../ecosystem/CROSS-PROJECT-CAPABILITIES.md#5-reconciliação-de-2026-12-10). O gate se aplica às condições, revisão e ambiente da sua evidência.

## Pacote de transferência · 2026-12-11

[Seção Studio do pacote](../../audits/TRANSFER-PACKAGE-2026-12-11.md#3-studio): contrato de condução de avatar por agente (desenho do LangCore, sem código AGPL), brief de worker do `langcore-vts-kit` e restrição Live2D para runtime Cubism.

## Transferência Meng To · 2026-12-11

Orquestrar importação e conferir perfil físico e percurso no motor consumidor, vinculados ao mesmo snapshot e ao contrato do Forge. [Complemento aos mantenedores](../../audits/TRANSFER-PACKAGE-2026-12-11.md#5-complemento-meng-to--autoria-de-ambientes) · [Auditoria LR-FORGE-055](../../repositories/mengto-skills/REPORT.md).

## Transferência MotionScript · 2026-12-11

Orquestrar o teste de importação e a conferência de eventos no consumidor pelo mesmo hash e perfil, com recibo de cancelamento. [Handoff LR-FORGE-056/057](../../audits/TRANSFER-PACKAGE-2026-12-11.md#6-complemento-motionscript).

## Estado operacional · 2026-12-11

A candidata de contas e supervisão contém Conversa por turnos, retomada, execução supervisionada e integração Unreal. A prioridade é a rodada M2 do Relatos pela rota normal do Studio, condicionada à autorização de desenvolvimento no host. [Reconciliação vigente](../../audits/TRANSFER-PACKAGE-2026-12-11.md#7-estado-dos-produtos-conferido-em-2026-12-11).

## Free Game Assets · 2026-12-11

Rota candidata para importar uma fixture autorizada no Unreal pelo adapter supervisionado, com recibos de escala, pivô, texturas, versão e licença. [Ficha LR-FORGE-058](../../repositories/free-game-assets/REPORT.md).

### Lia Avatar SDK · admissão e execução supervisionada

O estudo Codex/Blender preserva o transporte atual do Studio. A rodada com plugin fica em bancada separada e só transfere artefato com revisão e recibo. [Protocolo](../../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md)

## LR-CMP-010 · radar dirigido 18/12

Recibo de produção e percurso jogável, com Forge como autor e Studio como coordenador. [Radar e critérios de transferência](../../cross-project/gamedev/RADAR-X-2026-12-18.md)

- [LR-CMP-011 · Astra 3D Studio](../../cross-project/gamedev/ASTRA-3D-STUDIO-2026-12-19.md): revisão por passes dos bustos existentes e verificação do export com recibo F01.

- [LR-CMP-012 · radar de criadores](../../cross-project/gamedev/RADAR-PERFIS-2026-12-19.md) com ensaios e fronteiras de transferência.
