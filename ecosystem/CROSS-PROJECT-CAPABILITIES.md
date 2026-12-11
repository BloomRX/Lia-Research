# Capacidades transversais

Capacidades que aparecem em mais de um projeto. O objetivo é evitar que cada projeto
resolva o mesmo problema de forma incompatível — sem criar obrigação de adoção.

---

## 1. Inventário de capacidades compartilhadas

| Capacidade | Onde já existe | Onde falta | Fonte única de pesquisa |
|---|---|---|---|
| Catálogo de provedores de modelo | Lia-Project (`docs/research/LIA-MODEL-PROVIDER-CATALOG.md`), Model-Lab (`docs/05-FOUNDATION-MODEL-COMPARISON.md`) | Forge, Studio | `cross-project/model-routing/` |
| Roteamento por capability | Lia-Project (research de arquitetura de provider neutro) | todos | `cross-project/model-routing/` |
| Skills (Agent Skills) | Studio 16, Project 22, Model-Lab 9, Forge 1 | Hub só cataloga, não tem payload | `projects/lia-agent-hub/skills/` |
| Servidor/consumo MCP | Forge (`spriteforge-mcp.mjs`, 10 tools), Project (broker de tools) | Hub (descoberta), Studio | `cross-project/mcp/` |
| Voz (STT/TTS/VAD) | Lia-Project (voz supervisionada, Kokoro) | Forge, Studio | `cross-project/voice/` |
| Memória | Lia-Project (memória local + autorização de tools) | todos | `cross-project/memory/` |
| Build/validação Windows | Project, Forge, Model-Lab (ADRs 0004/0005) | Studio | `cross-project/hardware/` |
| Auditoria de licença de terceiros | Agent Hub (`SKILL-LICENSE-AND-PROVENANCE-AUDIT`) | Forge, Studio, Project | `cross-project/licensing/` |
| Design system / UI | Studio (`UI-UX-DESIGN-SYSTEM`), Project (UI/UX audit), Hub (Stitch briefs) | Forge parcial | `cross-project/interfaces/` |
| Aquisição de arquivos grandes | ninguém (download manual) | todos | `cross-project/downloads/` |
| Automação residencial | ninguém | Project + Hub | `cross-project/smart-home/` |

## 2. Capacidades já implementadas em código (não são Skills)

Medido no inventário do Agent Hub (`2026-11-15`, `arena/db625478`):

| Item | Quantidade | Onde | Natureza |
|---|---:|---|---|
| Capacidades de produção registradas | 49 | Forge `shared/capabilities/registry.mjs` | 16 implemented · 5 partial · 5 proposed · 24 planned |
| Ferramentas MCP implementadas | 10 | Forge `scripts/spriteforge-mcp.mjs` (servidor `lia-forge`) | `CONFIRMED` por código |
| Registros de catálogo de modelos | 44 catalogados · ~131 descobertos · **0 validados** | Project `docs/research/lia-capability-catalog/` | `CONFIRMED` por documento |

"0 validados" é o dado mais importante desta tabela: existe um catálogo de 44
registros e nenhum modelo foi medido no hardware de referência.

## 3. Duplicações que custam manutenção

| Duplicata | Tipo | Consequência |
|---|---|---|
| `lia-brand-check` (Forge) ≈ `lia-brand-consistency-review` (Model-Lab) | mesma função | duas regras de marca divergindo |
| `lia-agent-orchestration` (Project) ≈ `multi-agent-orchestration` (Model-Lab) ≈ `alethe` (terceiro) | mesma função | três contratos concorrentes |
| Catálogo de modelos em Project **e** Model-Lab | dados | dois números de "melhor modelo" |
| Documentação de arquitetura em Forge (`PRODUCT-ARCHITECTURE`) e Studio (`LIA-STUDIO-ARCHITECTURE-DECISIONS`) sobre a fronteira Forge↔Studio | arquitetura | risco de decisões contraditórias |

Registro de conflito: `decisions/PENDING/DR-0007-CONSOLIDACAO-SKILLS-DUPLICADAS.md`.

## 4. Regra de compartilhamento

```text
Pesquisa compartilhada  →  sim (este repositório)
Componente compartilhado →  só por decisão explícita dos donos
Dependência compartilhada → não
```

Um relatório pode dizer "os dois projetos precisam disto". Não pode dizer "os dois
projetos vão usar o mesmo módulo".

## 5. Reconciliação de 2026-12-10

A [transferência atualizada](../audits/TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) usa esta matriz para preservar donos e consumidores. As provas históricas mantêm seus pinos e ambientes.

| Capacidade | Dono e consumidores | Evidência e próximo gate |
|---|---|---|
| Registro de capacidades, licenças e proveniência | Hub governa catálogo. Hosts leem entradas aprovadas. Research mantém evidência | MVP, empacotamento e leitura seletiva publicados. Distribuição e licença da aplicação aguardam revisão |
| Biblioteca e armazenamento híbrido | Resource Catalog indexa e consulta. Forge, Studio e jogos usam a seleção autorizada | FTS5, Fab e rollback em fixtures. Testar NTFS, consulta autenticada, indisponibilidade de origem e hidratação seletiva |
| Contexto, lote, recibos e recuperação | Alethe e lia-agent-orchestration nos hosts. Hub expõe a operação e o Studio mantém os jobs | Lote e retomada limitados à operação certificada. Validar orçamento, perda de avisos, idempotência e custo observado |
| Sessões e cancelamento | Studio controla worker/build. Desktop controla os próprios processos. Hub controla as concessões da tarefa | Gates precisam reencontrar o mesmo snapshot e delimitar árvore de processos e saída |
| CSG, malha, rigs e atlas | Forge autor, Studio, Stage e jogos importam | Provas de contato por aresta e atlas RGBA valem nas fixtures medidas. Homologar pivôs, múltiplas páginas, skin+morph, rollback e round-trip no alvo |
| 2.5D | Forge autor, Stage e jogos consumidores opcionais | Recorte verificável de Lia e Robô Farol. Migração, rig completo, desempenho e Cubism seguem condicionados |
| Voz e memória | Desktop produto, VoiceStudio e Model Lab laboratórios | Voz em fixtures e bench separado. Falta escuta física, licença e duração sustentada no hardware |
| Design | Foundation mantém identidade, apps verificam interação e devolvem diffs | V1.2.0-FROZEN e prova de transferência. Atestar revisão, tokens e status por superfície |
| CI/CD | Cada produto mantém gate. Hub propõe política comum | Conferir a mesma revisão com teste focado, build/execução de consumidor e retenção mínima |

## 6. Autoria espacial e revisão

| Capacidade | Dono e consumidores | Aceite de transferência |
|---|---|---|
| Planta, relações espaciais, overrides e malha editável | Forge mantém documento, revisões, materiais e adaptadores de intercâmbio. Studio e motores consomem um snapshot | Mesmos IDs, eixos e unidades entre versões. O diff preserva edição manual e âncora. A promoção exige zero erros no Khronos glTF-Validator e reabertura do mesmo GLB no consumidor |
| Blockout, passagem, portas e spawn | Forge mantém o contrato físico e define o gate de NavMesh com o consumidor. O motor consumidor executa colisão e navegação. Studio orquestra o ensaio e confere os resultados | Rota lógica e física no mesmo snapshot. Abertura estreita e estado fechado reprovam fisicamente. NavMesh, movimento, query de porta e retorno ao controle continuam gates próprios |
| Revisão por câmera, referência, alfa e acessibilidade | Forge/Studio mantêm seus visualizadores. Foundation mantém V1.2.0-FROZEN. Desktop pode consumir um snapshot autorizado | Capturas por revisão, preset e viewport. Legibilidade, redução de movimento, zoom/teclado e fallback. Alfa reto e premultiplicado identificados no manifesto |
| Seleção de instruções e dependências | Agent Hub aplica a política de seleção, licença e concessões. Studio executa as tarefas do usuário | Zero execução na indexação. Recuperar avisos e diagnósticos. Medir bytes, chamadas e qualidade. Tokens offline ficam `not_reported` |

[Auditoria e limites](../repositories/mengto-skills/REPORT.md) · [Complemento aos mantenedores](../audits/TRANSFER-PACKAGE-2026-12-11.md#5-complemento-meng-to--autoria-de-ambientes) · [Prova](../cross-project/forge-engine/experiments/plan-to-level/README.md).
