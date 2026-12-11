# Índice — Lia Model Lab

---


> **Reauditoria de 2026-11-20.** Todo relatório externo listado aqui foi reavaliado
> nesta data (versão anterior, versão atual, mudanças, testes e conclusão). O detalhe
> está na seção `Reauditoria 2026-11-20` de cada `repositories/*/REPORT.md`;
> resumo por objeto em `audits/REAUDIT-2026-11-20.md`.

## 1. Pesquisa consolidada no Lia-Research

| ID | Tema | Relatório principal | Origem |
|---|---|---|---|
| `LR-LIC-005` | Licenças prontas: pesos de modelo têm licença própria, fora do framework | `cross-project/licensing/READY-TO-USE-LICENSES.md` | derivado de 18 relatórios |
| `LR-MODEL-006` | Roteamento com orçamento por chave e failover; free tiers **não** entram em produto | `repositories/freellmapi/REPORT.md` | pesquisa externa (novo) |
| `LR-AGENT-011` | Troca de harness sem perder contexto (handoff tipado) | `repositories/ai-memory/REPORT.md` | pesquisa externa (novo) |
| `LR-MODEL-003` | LFM3 (avaliação combinada Project + Model-Lab) | `cross-project/ai-models/LFM3-EVALUATION.md` | `docs/17-LFM3-RESEARCH.md` + `LIA-LFM3-EVALUATION.md` |
| `LR-MODEL-001` | Catálogo de modelos/providers | `cross-project/model-routing/MODEL-CATALOG-DIGEST.md` | `docs/05-FOUNDATION-MODEL-COMPARISON.md` + research do Project |
| `LR-MODEL-004` | Catálogo de capacidades (44/131/0) | `cross-project/ai-models/CAPABILITY-CATALOG-DIGEST.md` | `lia-capability-catalog/` |
| `LR-HW-001` | Windows 11 + RX 580 | `cross-project/hardware/WINDOWS-AMD-COMPATIBILITY.md` | `docs/08-HARDWARE-INFRASTRUCTURE.md` + research do Project |
| `LR-HW-002` | Consumo em desktop sempre ativo | `cross-project/hardware/RUNTIME-RESOURCE-RESEARCH.md` | `2026-11-14-runtime-resource-research.md` |
| `LR-AGENT-001` | Métricas de energia/FLOPs e contrato de engine | `repositories/openjarvis/REPORT.md` | externo (novo) |
| `LR-PROV-001` | RouterHub (provider rejeitado) | `repositories/routerhub/REPORT.md` | externo (novo) |
| `LR-FORGE-001` | Download de pesos com retomada (GPL) | `repositories/misterdownloadmanager/REPORT.md` | externo (novo) |
| `LR-STUDIO-004` | Contrato tipado de capability (`Role`/`Capability`/`InputRole`) e proibição de fallback silencioso | `repositories/artcraft/REPORT.md` | pesquisa externa (novo) |
| `LR-BENCH-001` | Disciplina de benchmark reproduzível | `repositories/sculptforge/REPORT.md`, `repositories/manimgx/REPORT.md` | externo (novo) |

## 2. ADRs do projeto (fonte canônica: o próprio projeto)

| ADR | Documento | Por que não foi copiado |
|---|---|---|
| 0001 | `docs/adr/0001-CONSOLIDATION.md` | decisão do projeto |
| 0002 | `docs/adr/0002-LOCAL-INFERENCE.md` | decisão do projeto |
| 0003 | `docs/adr/0003-INFERENCE-HARDENING.md` | decisão do projeto |
| 0004 | `docs/adr/0004-WINDOWS-MEMORY.md` | decisão do projeto (2 versões) |
| 0005 | `docs/adr/0005-WINDOWS-CONTROLLED-LAUNCHER.md` | decisão do projeto |
| 0006 | `docs/adr/0006-QWEN35-PINNED-CPU-PILOT.md` | decisão do projeto |

Registrados aqui como **contexto**, não reescritos. O Lia-Research não revoga nem
reinterpreta ADR de projeto.

## 3. Documentos com múltiplas versões (atenção)

| Documento | Versões | Ação recomendada |
|---|---:|---|
| `docs/13-GOVERNANCA-DE-EXPERIMENTOS.md` | 7 | consolidar na origem |
| `docs/08-HARDWARE-INFRASTRUCTURE.md` | 4 | consolidar; a maior (9,4 KB) é a mais nova |
| `docs/SOURCES.md` | 4 | consolidar |
| `docs/VALIDATION.md` | 4 | consolidar |
| `docs/16-REAL-INFERENCE-PILOT.md` | 4 | consolidar |

Nenhuma consolidação foi feita nesta base — é decisão e trabalho do projeto.

## 4. Skills (9) — únicas em `main` em todo o ecossistema

| Skill | Função | Licença no payload |
|---|---|---|
| `capability-mapping` | mapear capacidades | ❌ |
| `dataset-governance` | governança de dataset | ❌ |
| `experiment-reproducibility` | reprodutibilidade | ❌ |
| `finetuning-plan` | plano de fine-tuning | ❌ |
| `lia-brand-consistency-review` | revisão de marca | ❌ (duplica `lia-brand-check` do Forge) |
| `model-candidate-research` | pesquisa de candidato | ❌ |
| `model-evaluation` | avaliação de modelo | ❌ |
| `model-license-release-review` | gate de licença | ❌ (candidata a `NOTICE` obrigatório) |
| `multi-agent-orchestration` | orquestração | ❌ (duplica Project + `alethe`) |

## 5. Lacunas

| Lacuna | Situação |
|---|---|
| Nenhum modelo do catálogo validado no hardware real | 44 registros, 0 medições |
| Sem pesquisa dedicada de visão/multimodal | inexistente (diretório não criado — ver README §8 do Lia-Research) |
| Versões divergentes de medição | 5 documentos, até 7 versões |
| Benchmark de energia/FLOPs | inexistente; OpenJarvis é referência |

---

## Conferência de ponteiros — 2026-11-26: **não verificável**

Estado deste índice: **NÃO VERIFICADO**. Em 2026-11-26 `gh api repos/BloomRX/Lia-Model-Lab` devolveu
**HTTP 404**, e `search/code?q=Model-Lab+user:BloomRX` devolveu `total_count: 0` — o repositório não
está acessível a este token (privado, renomeado ou arquivado; não sabemos distinguir). As linhas acima
são o registro de 2026-11-17 e continuam descrevendo o que existia então.

O projeto está **pausado por decisão do dono** (2026-11-20: "Manter o Model Lab pausado até a máquina
Windows ser entregue"), e a validação hardware que ele exige não pode ser executada neste ambiente de
qualquer forma. Então a pendência aqui é de acesso, não de revisão vencida: ao reabrir o Lab, a primeira
medição é `git ls-tree -r --name-only origin/main`, e não um novo inventário de candidatas.

## 6. Handoff — recuperação interna (R33) e o estado de cada peça (R34, 2026-11-29)

A rodada 33 mediu **47** componentes primeiro-party na matriz (`audits/INTERNAL-RECOVERY-2026-11-28.md` §4 e
`data/inventory/internal-components-2026-11-28.tsv`), e a rodada 34 abriu uma linha por componente em
`data/inventory/internal-recovery-tracking-2026-11-29.tsv` com cinco estados separados — **pesquisa · recomendação · decisão de adoção ·
implementação · validação real**. A regra da casa vale: a pesquisa mede e recomenda, **não decide**
(`MISSION.md` §3), e nada aqui foi executado.

Três linhas da matriz falam do Model Lab, e as três são de **método**, não de modelo:

| Linha | O que a casa já tem | Estado |
|---|---|---|
| `D-D3` bancada de medição | `LiaVoiceStudio/run-lab.bat` (97.446 B, poliglota, um arquivo) com SHA-256 conferido do instalador, `lab/reports/environment.md` (15.618 B) e `lab/reports/evidence/a6-audiocpp-vulkan.txt` (2.628 B) | **AGUARDANDO** — o `BLOCKED` da Model Lab continua válido *para este sandbox*; o instrumento existe na máquina do dono |
| `S-C3` bancada de avaliação com ficha | `ChibiCreate/config/model_eval_registry.yaml` (36.137 B) + `models.lock.yaml` (29.922 B) + `quality_gates.yaml` (2.366 B) | **AGUARDANDO** — formato pronto para ser o molde da ficha do Lab |
| `E-E11` sonda de memória/ambiente | `ChibiCreate/scripts/chibi/memprobe.py` (14.636 B) com `tests/test_memprobe.py` (5.542 B) escrito | **AGUARDANDO** |

Nada aqui reabre a pausa do Lab (decisão do dono em 2026-11-20: manter pausado até a máquina Windows ser
entregue) — apenas registra que a medição em gfx803/Vulkan deixou de ser "não existe" para "existe em outro
repositório, esperando autorização de uso". A Rodada 04 não menciona o Lab; a menção mais próxima é o aceite
de Windows das demais frentes, que é o mesmo hardware.

**Guarda `DR-0024` — consolidação funcional, não fragmentação.** Esta seção tem **3** linhas com o `Model Lab` como destino (0 delas marcadas transversais: uma implementação, vários consumidores), distribuídas por família em: Voz e áudio 1 · Infraestrutura transversal 2. Nenhuma linha do Lab pede app novo: é medição e ficha dentro do que a base já tem. Nenhum item proposto aqui cria módulo, app, serviço ou UI novo — os repositórios de origem (`3d-create`, `3d-sprite`, `ChibiCreate`, `animations-free`, `ComfyUI_Colab`) são **origem tecnológica, não fronteira arquitetural**, e projeto de jogo (`ProjectRacers`, `waifus`, `maidcafe`) é consumidor e ambiente de validação, nunca módulo. Releitura linha a linha em `data/inventory/internal-consolidation-map-2026-11-29.tsv` · política em `MISSION.md` §4.1 · decisão em `decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md`.

## Atualização de transferência · 2026-12-10

[Plano por produto](../../audits/TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) e [matriz](../../ecosystem/CROSS-PROJECT-CAPABILITIES.md#5-reconciliação-de-2026-12-10). O gate se aplica às condições, revisão e ambiente da sua evidência. A frente segue pausada, com acesso e decisão de retomada pendentes.

## Estado operacional · 2026-12-11

Projeto pausado. A base mantém as medições históricas para uma eventual retomada autorizada. [Reconciliação vigente](../../audits/TRANSFER-PACKAGE-2026-12-11.md#7-estado-dos-produtos-conferido-em-2026-12-11).
