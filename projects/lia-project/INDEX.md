# Índice — Lia-Project

Pesquisa consolidada deste projeto. Cada linha aponta para o **relatório principal**;
quando o relatório vive em `repositories/` ou `cross-project/`, o ponteiro está indicado.

---


> **Reauditoria de 2026-11-20.** Todo relatório externo listado aqui foi reavaliado
> nesta data (versão anterior, versão atual, mudanças, testes e conclusão). O detalhe
> está na seção `Reauditoria 2026-11-20` de cada `repositories/*/REPORT.md`;
> resumo por objeto em `audits/REAUDIT-2026-11-20.md`.

## 1. Pesquisa consolidada no Lia-Research

| ID | Tema | Relatório principal | Origem no projeto |
|---|---|---|---|
| `LR-CMP-007` | Alethe v19 e fila Windows em comparação com a Epic | [Comparação UE 5.9](../../comparisons/UE59-AGENT-SWARM.md) | `.agents/skills/alethe` e `tools/alethe-queue` nas branches M8 |
| `LR-LIC-005` | Licenças prontas para cada dependência de terceiro (sem reabrir relatório) | `cross-project/licensing/READY-TO-USE-LICENSES.md` | derivado de 18 relatórios |
| `LR-SEC-007` | Checklist de auditoria com classe **desktop/IPC** e achado validado por schema | `repositories/cloudflare-security-audit-skill/REPORT.md` | pesquisa externa (novo) |
| `LR-MODEL-001` | Catálogo de modelos, providers e runtimes | `cross-project/model-routing/MODEL-CATALOG-DIGEST.md` | `docs/research/LIA-MODEL-PROVIDER-CATALOG.md` |
| `LR-MODEL-002` | Arquitetura neutra de providers | `cross-project/model-routing/PROVIDER-ARCHITECTURE-DIGEST.md` | `docs/research/LIA-MODEL-PROVIDER-ARCHITECTURE.md` |
| `LR-HW-001` | Windows 11 + AMD RX 580 | `cross-project/hardware/WINDOWS-AMD-COMPATIBILITY.md` | `docs/research/LIA-WINDOWS-AMD-MODEL-COMPATIBILITY.md` |
| `LR-MODEL-003` | LFM3 (avaliação) | `cross-project/ai-models/LFM3-EVALUATION.md` | `docs/research/LIA-LFM3-EVALUATION.md` + Model-Lab `docs/17-LFM3-RESEARCH.md` |
| `LR-HW-002` | Recursos em desktop sempre ativo | `cross-project/hardware/RUNTIME-RESOURCE-RESEARCH.md` | `docs/research/2026-11-14-runtime-resource-research.md` |
| `LR-MODEL-004` | Catálogo de capacidades (44 registros, 0 validados) | `cross-project/ai-models/CAPABILITY-CATALOG-DIGEST.md` | `docs/research/lia-capability-catalog/` |
| `LR-SEC-001` | Credenciais e fronteira de confiança | `cross-project/security/CREDENTIAL-AUDIT-DIGEST.md` | `docs/architecture/LIA-CREDENTIAL-OWNER.md`, `LIA-BETA-CREDENTIAL-AUDIT-2026-11-08.md` |
| `LR-VOICE-001` | Voz PT-BR (STT/TTS/transcrição nativa) | `cross-project/voice/VOICE-STACK-DIGEST.md` | `docs/product/M1-*`, `LIA-NATIVE-TRANSCRIPTION.md`, `LIA-NATIVE-SPEECH-PREVIEW.md` |
| `LR-UI-001` | Componentes de UI (Vercel UI SDK) | `repositories/vercel-ui/REPORT.md` | pesquisa externa (novo) |
| `LR-MCP-001` | Automação residencial (HA-MCP) | `repositories/ha-mcp/REPORT.md` | pesquisa externa (novo) |
| `LR-AGENT-001` | Padrões de agente local (OpenJarvis) | `repositories/openjarvis/REPORT.md` | pesquisa externa (novo) |

## 2. Pesquisa existente que permanece **apenas na origem** (não consolidada)

Documentos de alto valor que este repositório referencia mas não reproduz:

| Documento | Bytes | Branch | Por que não foi copiado |
|---|---:|---|---|
| `docs/reports/LIA-DESKTOP-ARCHITECTURE-AUDIT-2026-11-16.md` | 66 KB | `arena/7fa837f0` | auditoria específica de código; muda com o código |
| `docs/reports/LIA-UI-UX-AUDIT-2026-11-14.md` | 49 KB | sessão | idem |
| `docs/reports/LIA-VALIDATION-MATRIX-5EC464E-2026-11-14.md` | 55 KB | sessão | matriz de SHA específico |
| `docs/architecture/LIA-NATIVE-PROVIDER-COVERAGE.md` | 100 KB | sessão | dados por provider, vence rápido |
| `docs/architecture/LIA-STAGE-DEPENDENCY-MAP-2026-10-28.md` | 77 KB | sessão | mapa de dependência de código |
| `docs/architecture/LIA-NEXT-DECOUPLING-PLAN.md` | 51 KB | sessão | plano de execução do projeto |
| `docs/reports/LIA-GLOBAL-BRANCH-RECONCILIATION-2026-11-16.md` | 27 KB | sessão | estado de branches, vence rápido |
| `docs/reports/LIA-BETA-READINESS-PLAN-2026-11-14.md` | 54 KB | sessão | plano |
| `docs/architecture/decisions/DECISION-RECORD-2026-11-16.md` | 23 KB | sessão | decisão do projeto (é do projeto, não da base) |
| `docs/reports/LIA-STT-SECURITY-AUDIT-2026-11-14.md` | 17 KB | sessão | resumido em `LR-SEC-001` |

Regra aplicada: relatório que descreve **estado de código** pertence ao projeto; o
Lia-Research registra a conclusão durável e o ponteiro.

## 3. Skills do projeto (22)

| Skill | Função | Licença no payload | Observação |
|---|---|---|---|
| `lia-agent-evaluation` | avaliação de agente | ❌ ausente | |
| `lia-agent-orchestration` | orquestração | ❌ | sobrepõe `multi-agent-orchestration` (Model-Lab) |
| `lia-ai-sdk-integration` | integração AI SDK | ❌ | |
| `lia-browser-automation` | automação de navegador | ❌ | risco de egress; o padrão que resolve metade do problema está auditado em `LR-FORGE-014` §4 (lista local + cache de veredito de 6 h + payload cortado em 140 caracteres, sem ler conteúdo nem teclas) |
| `lia-electron-cdp-debugging` | depuração CDP | ❌ | |
| `lia-eventa-ipc` | IPC | ❌ | |
| `lia-pnpm-workspaces` | monorepo | ❌ | |
| `lia-regression-investigation` | investigação de regressão | ❌ | |
| `lia-release-gate` | gate de release | ❌ | candidato a ter manifesto de workflow |
| `lia-safe-change` | mudança segura | ❌ | |
| `lia-security-review` | revisão de segurança | ❌ | desenho mínimo de fila de triagem medido em `LR-SEC-009` (Chatwoot: 211 linhas de Python, `state=triage` → issue com prioridade por severidade) e inventário leve em `LR-FORGE-016` §5 (`opf/recense`: Syft + Grype sem servidor, MIT) |
| `lia-test-discipline` | disciplina de teste | ❌ | |
| `lia-ui-quality-review` | qualidade de UI | ❌ | poderia usar molde de `ai-design-skills` |
| `lia-unocss-ui` | estilo | ❌ | |
| `lia-visual-evidence` | evidência visual | ❌ | |
| `lia-voice-diagnostics` | diagnóstico de voz | ❌ | |
| `lia-vue-development` | Vue | ❌ | |
| `lia-vue-testing` | teste Vue | ❌ | |
| `lia-windows-electron-validation` | validação Windows | ❌ | |
| `stage-runtime-debugging` | runtime do Stage | ❌ | |
| `airi-upstream-integration` | integração AIRI | ❌ | |
| `alethe` | orquestração (terceiro vendorizado) | ✅ próprio | `FORK_CANDIDATE`; requer auditoria de patches |

Fonte: `LIA-SKILLS-INVENTORY.md` (`Lia-AgentHub@bd4bfbb`, 2026-11-15), verificada
contra a árvore do Lia-Project em 2026-11-17.

## 4. Lacunas declaradas

| Lacuna | Situação |
|---|---|
| Nenhuma Skill com licença no payload | 22/22 sem licença → bloqueia distribuição |
| Nenhum modelo do catálogo validado | 44 catalogados, 0 medidos |
| Duas pesquisas de provider concorrentes | consolidação exige decisão de produto |
| `main` sem a pesquisa de novembro | 511 documentos fora de `main` |

---

## 5. Conferência de ponteiros — 2026-11-26

Medição desta sessão (`gh api` na `main`; ver `audits/RECONCILIACAO-OPERACIONAL-2026-11-26.md` §2.1).
Os dossiês e tabelas acima ficam como registro datado de 2026-11-17; só o que segue vale hoje.

| Afirmação anterior | Estado hoje |
|---|---|
| "Branches `arena/*` permanecem como registro histórico; o conteúdo citado nelas **não foi integrado à `main`**" | **superada** — restou **1** branch (`main`); `005a324` foi consolidada. `main` @ `72c44425` com **833 commits** |
| `docs/research/LIA-WINDOWS-AMD-MODEL-COMPATIBILITY.md`, `LIA-LFM3-EVALUATION.md`, `2026-11-14-runtime-resource-research.md`, `LIA-ORNITH-WEIGHTS-RESEARCH.md` permanecem na origem | **ENTREGA CONCLUÍDA** — os quatro estão na `main`, e o próprio `docs/reports/LIA-RESEARCH-TRANSFER-RECONCILIATION.md` (10.452 B, lido) os classifica `Research reference`, cópia byte a byte, "nenhum documento classificado como Canonical nesta rodada" |
| "`LIA-NATIVE-PROVIDER-COVERAGE.md`, `LIA-STAGE-DEPENDENCY-MAP-2026-10-28.md`, `LIA-NEXT-DECOUPLING-PLAN.md`, `LIA-DESKTOP-ARCHITECTURE-AUDIT-2026-11-16.md`, `LIA-UI-UX-AUDIT-2026-11-14.md`, `LIA-BETA-READINESS-PLAN-2026-11-14.md`, `LIA-GLOBAL-BRANCH-RECONCILIATION-2026-11-16.md`, `DECISION-RECORD-2026-11-16.md`, `LIA-STT-SECURITY-AUDIT-2026-11-14.md` permanecem apenas na origem" | **ENTREGA CONCLUÍDA** para os nove — todos na `main`, alguns maiores do que registramos (70,5 KB / 101,9 KB). O §4 deles como "leitura pendente" permanece válido: ainda não os lemos |
| gap "511 documentos fora de `main`" | **resolvido com uma exceção**: das linhas de §2 que a base citava, só `docs/reports/LIA-VALIDATION-MATRIX-5EC464E-2026-11-14.md` **não** está na `main` (busca na árvore: ausente) |
| gap "Nenhuma Skill com licença no payload" | **refinado**: 21 `SKILL.md` na `main`, **1** com `LICENSE` (`alethe/LICENSE`, 1.069 B). restam 20 sem. O bloqueio de distribuição continua, com base menor |
| `lia/core/src/memory/{contracts,store,context}.ts` + `lia/core/test/memory-store.test.ts` | presentes na `main` (1.355 / 8.791 / 2.132 / 6.811 B) e **lidos como código nesta sessão**; nenhum teste foi executado por nós → a comparação com fornecedores está em `LR-CMP-006` §2, §7 |

Novo pointer que faltava: `MODEL-CATALOG-DIGEST`/`PROVIDER-ARCHITECTURE-DIGEST`/`PROVIDER-RECOMMENDATIONS-DIGEST`
têm hoje equivalentes na `main` (`docs/research/LIA-MODEL-PROVIDER-{CATALOG,ARCHITECTURE,RECOMMENDATIONS}.md`)
classificados pelo Project como **`Pending transfer`** — ou seja, o catálogo canônico continua
`lia-capability-catalog/` e a nossa pesquisa entra como insumo a reconciliar, não como substituta.

## 6. Handoff — recuperação interna (R33) e o estado de cada peça (R34, 2026-11-29)

A rodada 33 mediu **47** componentes primeiro-party na matriz (`audits/INTERNAL-RECOVERY-2026-11-28.md` §4 e
`data/inventory/internal-components-2026-11-28.tsv`), e a rodada 34 abriu uma linha por componente em
`data/inventory/internal-recovery-tracking-2026-11-29.tsv` com cinco estados separados — **pesquisa · recomendação · decisão de adoção ·
implementação · validação real**. A regra da casa vale: a pesquisa mede e recomenda, **não decide**
(`MISSION.md` §3), e nada aqui foi executado.

O Desktop é o produto com mais linhas da matriz **já resolvidas dentro de casa** — e o que se moveu nesta
semana foi exatamente na direção que a rodada 33 apontou.

| Linha | Estado em 2026-11-29 |
|---|---|
| `D-D1` memória (`lia/core/src/memory/{contracts,store,context,markdown}.ts`) e `D-D2` voz Kokoro | **JÁ INCORPORADO** na `main` (`bae77237ec`, inalterada) — a recomendação da R33 era *não reintegrar*, e continua sendo |
| `D-D5` QA de avatar nativo/Home | **EM CURSO**: `codex/forge-humanoid-stage` moveu `14bfa81ef4` → **`e42ac87a74`** (2 commits de 2026-11-29), ahead 4 → **6**, 16 arquivos, com `docs/reports/LIA-DESKTOP-FORGE-HUMANOID-WINDOWS.md` (90 linhas), `presence-avatar-ipc.test.ts` novo e `.github/workflows/lia-native-windows.yml` +9 linhas |
| `D-D3` bancada de medição Windows+AMD (`run-lab.bat`, 97.446 B) | **AGUARDANDO** — é o instrumento que a Model Lab nunca pôde rodar aqui |
| `D-D4` corpus PT-BR (`lab/reports/corpus/`, 11 arquivos / 1.854 B) | **AGUARDANDO** — não há caso de voz registrado na pesquisa (0 dos 41 objetos cobertos citam PT-BR) |
| `E-E5` DevKit em 5 cópias | **PRESENTE como fork**: o `Lia-Project` carrega o `project_cli.py` da pasta tools, de **67.982 B** (o maior dos 5) e `DevKit.bat` de **5.604 B** — os outros 4 têm 1.040 B (`70111a72`) |

Duas coisas que o produto fez sem a pesquisa pedir, e que merecem registro: (i) o documento do Stage traz um
defeito medido — `VRM.update()` copiando pose por cima do `AnimationMixer`, com o cosseno de `leftUpperArm`
em `1` onde a trilha de −60° previa `0,5`; (ii) a fixture de terceiros entrou **com `robo-pendulo.LICENSE`
(1.172 B, MIT) ao lado** e a variante animada nasce só na pasta de evidências. É o padrão que a rodada 33
pediu para o `3d-create` (`R-1`), resolvido por outro produto.

Lacuna que a régua expôs e ninguém tinha nomeado: a árvore de 686 blobs da `main` devolve **0** ocorrências de
`a11y`, `accessib`, `aria-`, `screen-reader`, `leitor de tela`, `teclado` e `keyboard` — e a Rodada 04 pede
justamente Electron com teclado e leitor de tela.

**Guarda `DR-0024` — consolidação funcional, não fragmentação.** Esta seção tem **18** linhas com o `Desktop (Lia-Project)` como destino (7 delas marcadas transversais: uma implementação, vários consumidores), distribuídas por família em: Infraestrutura transversal 11 · Animação e movimento 3 · Voz e áudio 2 · acervo 2. O gate de avatar nativo do Desktop e o `rig_profiles.py` do Forge convergem para **um** vocabulário de rig, em vez de dois esqueletos privados. Nenhum item proposto aqui cria módulo, app, serviço ou UI novo — os repositórios de origem (`3d-create`, `3d-sprite`, `ChibiCreate`, `animations-free`, `ComfyUI_Colab`) são **origem tecnológica, não fronteira arquitetural**, e projeto de jogo (`ProjectRacers`, `waifus`, `maidcafe`) é consumidor e ambiente de validação, nunca módulo. Releitura linha a linha em `data/inventory/internal-consolidation-map-2026-11-29.tsv` · política em `MISSION.md` §4.1 · decisão em `decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md`.

## Atualização de transferência · 2026-12-10

[Plano por produto](../../audits/TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) e [matriz](../../ecosystem/CROSS-PROJECT-CAPABILITIES.md#5-reconciliação-de-2026-12-10). O gate se aplica às condições, revisão e ambiente da sua evidência.

## Transferência Meng To · 2026-12-11

Visualização sob demanda, teclado e movimento reduzido como referências P1. [Ficha LR-FORGE-055](../../repositories/mengto-skills/REPORT.md#6-ux-seleção-e-eficiência).

## Estado operacional · 2026-12-11

A D02 e o diagnóstico do catálogo do Agent Hub estão em candidatas. Acompanhar primeiro uso, integração de capacidades e aceite visual no Desktop. [Reconciliação vigente](../../audits/TRANSFER-PACKAGE-2026-12-11.md#7-estado-dos-produtos-conferido-em-2026-12-11).

### NanoLive2D Studio · runtime 2D opcional

`LR-FORGE-059` registra a hipótese de rodar um rig próprio no Stage do Desktop após validar autoria no Forge. O protocolo inclui regressões de carregamento VRM, expressões, clipes e recuperação de dispositivo. [Parecer Desktop](../../repositories/nano-live2d-studio/REPORT.md#8-runtime-opcional-para-lia-desktop)

### Lia Avatar SDK · consumo compartilhado

Waifu e Forge são os primeiros consumidores planejados. O Stage existente é referência do teste de regressão VRM e Three.js é candidato inicial de backend. [SDK e consumidores](../../cross-project/lia-avatar/HANDOFF.md#2-consumidores-e-adaptadores)

### Companions de voz e avatar · 2026-12-14

[AIRI](../../repositories/airi/REPORT.md), [Open-LLM-VTuber](../../repositories/open-llm-vtuber/REPORT.md), [Amica](../../repositories/amica/REPORT.md), [ChatdollKit](../../repositories/chatdollkit/REPORT.md) e [AITuber OnAir](../../repositories/aituber-onair/REPORT.md) são referências para a bancada de voz, interrupção, memória e interoperabilidade. A revisão documental mantém o Stage existente como baseline do Desktop/Waifu. [Reauditoria](../../audits/CATALOGO-UPSTREAM-COMPANIONS-2026-12-14.md)
