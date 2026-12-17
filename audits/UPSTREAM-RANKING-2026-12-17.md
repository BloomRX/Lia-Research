# As 20 oportunidades de maior impacto — deltas de upstream 2026-12-17

| Campo | Valor |
|---|---|
| Base | `data/inventory/upstream-deltas-2026-12-17.tsv` — **135 linhas**: 114 medidas nesta rodada + 19 reutilizadas da análise focal da PR #29 + 2 pesos verificadas por canal próprio · relatório `audits/UPSTREAM-DELTAS-2026-12-17.md` |
| Critério de ordenação | impacto no nosso produto × força da evidência × custo do primeiro teste. Não é ordenado por "tamanho do upstream" |
| Relação com a PR #29 | as 8 linhas do ranking dela tratavam de avisos de segurança e retomada; **aqui nada se repete como conclusão** — onde a fonte é a mesma (`mcpvault`, `MaterialX`, `rembg`), o ângulo é novo e soma |
| Estado | **triagem com parecer lido**. Nenhuma execução. Métricas de autor = `REPORTED` |
| Como ler prioridade | **P0** = mexe em decisão já tomada · **P1** = libera capacidade ou fecha lacuna · **P2** = vale teste, sem prazo · **P3** = registro |

**Resumo.** **7** itens são de direitos ou portão de uso (1, 11, 13, 15, 18, 19, 20), **7** de capacidade técnica do Forge/Avatar (3, 4, 5, 6, 10, 16, 17) e **6** de Studio/Agent Hub (2, 7, 8, 9, 12, 14). O item 1 carrega também um ganho técnico de render headless em CPU.

---

### 1 · `islandmed/SculptForge` — a exceção de scripting reabre `LR-FORGE-002` — **P0**
**Evidência.** Pino `363e2b86` (2026-11-17) → HEAD `d373c74f`, 3389 commits; `LICENSE-EXCEPTION.md` `added` (+51/−0) no intervalo, primeiro commit `9443518da4` em **2026-11-18T02:32:02Z**, único commit que já tocou o arquivo. O arquivo **não existe no pino** (404) e **existe em `v0.16.15`** (2938 bytes). Releases novas: v0.16.12→v0.16.15.
**Oportunidade.** Dois ganhos no mesmo pacote: (a) **direitos** — a exceção §7 do GPLv3 libera scripts, add-ons, plug-ins e ferramentas que usem SculptForge *somente* pela API Python, CLI, **servidor MCP** (`sculptforge-cli --mcp`) ou SDK de plug-in, mesmo rodando no mesmo processo (`import sculptforge`); (b) **técnica** — `v0.16.15` adiciona `save_image` que renderiza PNG em **CPU, sem janela, display ou GPU**, e `v0.16.14` traz `render_bridge backend=eevee` com hero still e turntable de 2 a 120 quadros pedindo confirmação do binário antes de executar.
**Produto.** Lia Forge.
**Correspondência.** `LR-FORGE-002` = DOCUMENTED / BLOCKED / REFERENCE_ONLY por GPL puro. O bloqueio como entendemos hoje está superado na superfície, não no código.
**Recomendação.** REABRIR_FICHA; ADAPTAR_VIA_MCP_CLI_API.
**Risco.** Alto se lido errado: nada autoriza copiar código do SculptForge; as bindings, o MCP server e o runtime de plug-in continuam GPLv3 com obrigação de ofertar fonte; **o nosso pino não carrega a exceção**; e DR-0025 manda motor próprio.
**Próximo teste mínimo.** Decidir a política (parecer humano), e só então subir o pino para uma tag que declare a exceção e rodar `sculptforge-cli -c 'open path=...; save_image path=... preset=front'` headless, medindo RAM/pico e tempo na máquina de referência.

### 2 · `bitbonsai/mcpvault` — anotações MCP padrão, e varredura 60% mais rápida sem índice — **P0**
**Evidência.** Sem pino (INDETERMINADA no diff), mas **4 releases estáveis** no período: v0.18.8, v0.18.9, v0.19.0 (2026-12-13), v0.19.1 (2026-12-14), corpo lido na API.
**Oportunidade.** `v0.19.1`: **as 18 ferramentas MCP declaram `readOnlyHint`, `destructiveHint` e `openWorldHint`**, para o cliente distinguir leitura de mutação. `v0.19.0`: varredura 60%+ mais rápida **sem índice e sem processo de fundo** (`search_notes` 2,8×, `list_all_tags` 2,9×, `get_vault_stats` 4,2×, `get_notes_info` 2,0× lendo só os primeiros 16 bytes). Corresponde a duas fraquezas nossas: supervisão de ferramentas no Agent Hub e economia de varredura na memória operacional.
**Produto.** Lia Agent Hub / Studio.
**Correspondência.** A PR #29 tratou `mcpvault` pelo advisory GHSA-2rq3-fph9-7r5q; o ângulo de anotação e varredura é novo.
**Recomendação.** ADAPTAR_PADRAO (não o serviço).
**Risco.** Baixo de licença, médio de acoplamento se copiarmos a semântica sem o resto do protocolo.
**Próximo teste mínimo.** Rodar v0.19.1 num vault nosso e inspecionar como as anotações aparecem no `tools/list` do MCP; conferir se o nosso hub as propaga ou ignora.

### 3 · `storytold/texturecraft` v0.7.3 — o único sinal de GPU de heap pequeno em toda a rodada — **P0**
**Evidência.** Pino `b65ef83c` (inventário) → HEAD, 1175 commits; **4 releases estáveis** após o pino: v0.7.0, v0.7.1, v0.7.2, v0.7.3 (2026-12-10), corpo lido.
**Oportunidade** (4 releases no período: v0.7.0→v0.7.3). Projetos grandes abrem **~8× mais rápido**; **GPUs Vulkan de heap pequeno não caem mais**; reset de driver de GPU passa a salvar e reiniciar; uso de cache de GPU exposto na barra de status; composição de costuras na GPU; pressão de caneta em X11, Wayland e macOS. É o item mais próximo do nosso recorte de 16 GB + RX 580 em 114 fontes.
**Produto.** Lia Forge.
**Recomendação.** TESTE_MINIMO_LOCAL.
**Risco.** A família `storytold` tem `NOTICE` crescendo (item 19) — testar ≠ incorporar.
**Próximo teste mínimo.** Isolar o ganho abrindo o maior projeto do nosso corpus em v0.7.2 e v0.7.3 com a mesma cena (a nota de 8× é do v0.7.3) e medir o salto do estado pinado até v0.7.3 como um todo — tempo de abertura e pico de RAM; depois forçar carga acima do heap da RX 580 e observar.

### 4 · `AcademySoftwareFoundation/MaterialX` v1.39.6 — o advisory e o conteúdo que faltava, juntos — **P0**
**Evidência.** Pino `8e36e886` → v1.39.6 publicado 2026-12-02, 3 commits no intervalo; corpo lido.
**Oportunidade.** A spec PBR ganha **equações de scattering** e **definições de shading model** (fundamentos de BSDF/EDF/VDF e a composição funcional de Standard Surface, UsdPreviewSurface, glTF PBR e OpenPBR), mais **camadas verticais de BSDF opacos** em linguagens de shading de hardware e MDL. A PR #29 abriu advisory P0 (MaterialX até 1.39.5, corrigido em 1.39.6) — o mesmo salto traz exatamente o conteúdo que o nosso caminho de materiais procurava como vocabulário.
**Produto.** Lia Forge (materiais) e Lia Avatar (glTF/OpenPBR).
**Recomendação.** ATUALIZAR_PIN.
**Risco.** Baixo tecnicamente; o alto é burocrático — pinos de inventário precisam de revalidação.
**Próximo teste mínimo.** Executar o plano de teste do advisory da PR #29 sobre v1.39.6 com os nossos arquivos `.mtlx` e comparar as definições novas com o que o Forge implementa hoje por conta.

### 5 · `mapbox/earcut` v3.2.5 — três falhas reproduzíveis de tesselagem, baratas de testar — **P1**
**Evidência.** Pino `934e54d8` com status ANALISADO no vínculo de inventário do Avatar → v3.2.5 (2026-12-15), 2 commits; corpo lido.
**Oportunidade.** Corrigem pontes de furo que geravam triângulos sobrepostos ou fora do polígono (layouts espelhados), **estouro de pilha** em polígonos que exigem subdivisão muito profunda, **lentidão quadrática** em convexos grandes (10k lados) e resultado errado para malhas clockwise. Todas regressões do v3.1 — o tipo de bug que atravessa silenciosamente para o nosso export.
**Produto.** Lia Forge / Lia Avatar.
**Recomendação.** TESTE_MINIMO_LOCAL.
**Próximo teste mínimo.** Rodar os três casos citados contra o tessellador que usamos hoje; se o nosso caminho próprio falhar onde o deles já corrigiu, o caso vira fixture permanente.

### 6 · `elalish/manifold` v4.0.0 — malhas sem triângulos degenerados — **P1**
**Evidência.** Pino `8b54948c` → v4.0.0 (2026-12-09), 106 commits; corpo lido.
**Oportunidade.** Major depois de dois anos: API reorganizada e consistente entre bindings e **saída praticamente livre de triângulos degenerados**, com geometria marginal tratada. O autor atribui boa parte do ritmo da manutenção a contribuidores trazidos por LLMs — dado relevante para a nossa própria tese de superfície legível por agente.
**Produto.** Lia Forge.
**Correspondência.** DR-0025 decide motor próprio: `manifold` entra como comparador e gerador de casos de falha, não como substituto.
**Recomendação.** TESTE_MINIMO_LOCAL (como régua).
**Próximo teste mínimo.** Passar o corpus de malhas do Forge pelas operações booleanas do v4.0.0 em CPU, contar degenerados na saída e comparar com o caminho atual.

### 7 · `elementalsouls/Claude-BugHunter` v2.1.1 — catálogo de classes de falha para as nossas superfícies de agente — **P1**
**Evidência.** 155 commits no intervalo, v2.1.1 (2026-12-15); corpo lido com os IDs dos advisories.
**Oportunidade.** Quatro GitHub Security Advisories de uma vez: DNS rebinding em painel (validação de `Host`), neutralização de meta-caracteres de shell em sonda `curl`, supply-chain em instalar-fonte, e um **cluster de endurecimento de "scope-gate fail-open"** + persistência de callback OOB para XSS cego. A classe "gate de escopo que falha aberto" é exatamente a que nos assusta no Agent Hub.
**Produto.** Lia Agent Hub (segurança) / Studio.
**Recomendação.** REFERENCIA_DE_HARDENING (ler os advisories, não instalar a ferramenta).
**Próximo teste mínimo.** Para cada um dos quatro GHSA, escrever um caso negativo contra a nossa superfície correspondente — sem instalar nada.

### 8 · `backnotprop/plannotator` v0.29.36–37 — "regras só para coordenadores" — **P1**
**Evidência.** Diff saturado (10000 commits, 300 arquivos — piso), mas releases v0.29.34→v0.29.37 (2026-12-16) com corpo lido.
**Oportunidade.** Regras agora **alcançam apenas os agentes coordenadores**; "Ship it" virou comando `/ship`; threads longas renderizam mais rápido; botões respondem ao primeiro toque no celular; o plano desenha títulos, tabelas e quebras como o GitHub faz. É economia de turnos e de tokens por construção de política, não por prompt.
**Produto.** Lia Studio (coordenação, delegação).
**Recomendação.** TESTE_COM_PARÂMETROS.
**Próximo teste mínimo.** Contar, numa corrida real do Studio com 3 delegações, quantas intervenções humanas a política "regra só para coordenador" elimina.

### 9 · `MemPalace/mempalace` v3.12.0 — o que uma memória em grafo precisa corrigir — **P1**
**Evidência.** Sem pino (INDETERMINADA); 4 releases no período (v3.9.0, v3.10.0, v3.11.0, v3.12.0 de 2026-11-12), corpo lido — os dois nomes que a memória de sessão atribuía a este release ("Palace Query Language" e identidades `host:harness:project`) **não aparecem** no corpo nem no changelog verificado.
**Oportunidade.** Mantém texto e bytes de origem íntegros, **re-mines interrompidos passam a ser recuperáveis**, reduz o trabalho de manter palácios grandes, corrige **colisões de identidade de grafo**, **duplicatas de checkpoint concorrentes**, filtragem de documentos e paginação newest-first. São os mesmos eixos que a nossa memória robusta precisa resolver, já nomeados por quem rodou o problema.
**Produto.** Lia (memória) / Lia Agent Hub.
**Risco.** Exige Python ≥3.10 (quebra de ABI nos wheels nativos).
**Próximo teste mínimo.** Interromper um re-mine no meio sobre corpus nosso e ver se a retomada é limpa; registrar os mesmos pontos no nosso pipeline.

### 10 · `EL4CTEO/blender-skills` v2.1.1 — 28 skills e 45 ferramentas sem GUI para Blender 5.2 LTS — **P1**
**Evidência.** Pino → HEAD com 6 commits, v2.1.1 (2026-12-16), corpo lido.
**Oportunidade.** Superfície headless madura o bastante para corrigir um bug de *honestidade de saída*: `export_asset` passou a **recusar valores de `--set` que desligam a exportação selection-only**, porque escreviam a cena inteira reportando só os objetos escolhidos. O runner escolhe o patch mais novo do Blender e acha mais instalações no Windows.
**Produto.** Lia Forge (produção artística por agente) / Studio.
**Correspondência.** Não temos equivalência de catálogo de ferramentas de Blender sem GUI.
**Próximo teste mínimo.** Executar 3 das 45 ferramentas no nosso Blender e marcar quais substituem jobs manuais; checar a semântica de seleção na exportação.

### 11 · Pesos `Takenoko12345678/i-See-through` — camadas e profundidade em CPU — **P1**
**Evidência.** Cartão do modelo consultado por página (2026-12-17): 4 ONNX FP32, 191 714 558 bytes somados, ZIP SHA-256 `872933e1…e364`; comparação publicada 576×1024, M5, uma corrida: **7,96 s vs 307,92 s** do See-through original; concordância de cor **83,62%** vs 25,89% (3 canais ±5, 309 149 pixels com α≥128); o rival chegou a +2,08 GiB de swap.
**Oportunidade.** Decompor ilustração em camadas editáveis + profundidade relativa **em CPU, em segundos**, exportando PSD: é pré-processamento direto para rigging 2D e para o pipeline de assets do Avatar.
**Risco / portão de direitos.** O cartão declara que os pesos foram **treinados com saídas do `shitagaki-lab/see-through`** e manda ler `NOTICE`, o cartão e `third_party` antes de usar ou compartilhar. É um caso de proveniência derivada, não de licença limpa.
**Recomendação.** TRIAGEM_DIRIGIDA; nada de incorporar asset.
**Próximo teste mínimo.** Ler os termos; se liberarem, rodar `i-seethrough --check-models` e uma ilustração nossa de 576×1024, medindo tempo e pico de RAM nos 16 GB.

### 12 · `infiniflow/ragflow` v1.0.0 / v1.1.0 — reescrita que reduz recurso — **P2**
**Evidência.** Sem pino; v1.0.0 (2026-11-06, "pronto para produção, **reescrito em Go**, reduz overhead de implantação e de execução, Agentic Chat novo") e v1.1.0 (2026-12-07, **modo standalone single-process** que "usa menos recursos"); corpos lidos.
**Oportunidade.** Referência de como um stack de RAG enxuga dependência operacional — o oposto do que precisamos hoje, que é montar serviço pesado para experimentar.
**Produto.** Lia Agent Hub (contexto).
**Recomendação.** REFERENCIA. Próximo teste: ler o que o modo single-process muda em processo e memória; não subir serviço agora.

### 13 · `l0ng-ai/openidea` v0.1.59–0.1.60 — Swarm multi-agente com comparação de modelos — **P2**
**Evidência.** 4255 commits (piso), v0.1.60 (2026-12-13): Swarm mode com tentativas paralelas de vários agentes e comparação de modelos; v0.1.59: agentes embutidos (CodeBuddy Code, Jcode) e ferramentas MCP de banco; sinal de direitos `NOTICE` +5 e `THIRD_PARTY_LICENSES.md` +141/−5.
**Produto.** Lia Studio / Agent Hub.
**Recomendação.** TRIAGEM_DIRIGIDA + RELE_ANTES_DE_USAR. Próximo teste: mapear só a política de paralelismo e como ela apresenta o resultado da comparação; não instalar.

### 14 · `garrytan/gstack` v1.112.0.0 → v1.112.1.0 — disciplina de release de regressão — **P2**
**Evidência.** Duas releases em 24 h (2026-12-16 e 2026-12-17), corpo lido: a v1.112.1.0 é **rotulada como regression release** no texto, citando o issue, o rótulo `regression` e o SHA que o referencia, com o motivo (CI quebrado por limite de taxa anônimo do Docker Hub); a v1.112.0.0 adiciona a skill **somente-leitura** `/merge-queue` e um **avaliador determinístico de convergência de revisão**.
**Produto.** Lia Research (changelog) / Studio.
**Recomendação.** ADAPTAR_DISCIPLINA. Próximo teste: adotar o formato de registro de regressão no nosso changelog e o padrão "skill declarada read-only" no catálogo de Skills.

### 15 · `remotion-dev/remotion` — portão de direitos antes de tocar em plugin de agente — **P2**
**Evidência.** `packages/agent-plugin/LICENSE` **modificado** (+49/−21) e `packages/antigravity-plugin/LICENSE` **adicionado** no intervalo pino→HEAD (620 commits, lista no teto de 300).
**Produto.** Lia Studio / Research (vídeo programático).
**Recomendação.** RELE_ANTES_DE_USAR. Próximo teste: ler os dois textos; nenhum aproveitamento antes.

### 16 · `JannisX11/blockbench` v5.2.4 — correções de IK que descrevem a nossa classe de bug — **P2**
**Evidência.** v5.2.4 (2026-11-30), corpo lido: IK **com jitter/giro quando um ancestral da cadeia é animado**, cadeias retas alinhadas ao alvo que não dobravam, textura errada no editor UV de alguns formatos.
**Produto.** Lia Forge (rigging) / Avatar.
**Próximo teste mínimo.** Reproduzir o cenário de ancestral animado no nosso rig de teste; se o mesmo padrão aparecer, o caso vira fixture do módulo de animação.

### 17 · `juliangarnier/anime` v5.1.0 — breaking change no cruzamento com three.js — **P2**
**Evidência.** v5.1.0 (2026-12-16), corpo lido: booleano agora **preserva tipo** em objetos, alvos three.js e propriedades DOM (CSS e variáveis CSS continuam recebendo 0/1), e o flip acontece na metade do tween.
**Produto.** Lia Avatar / Design Foundation.
**Recomendação.** ATENCAO_A_BREAKING (só onde usamos anime com three.js). Próximo teste: inspecionar se há uso nosso; se houver, um smoke de propriedade booleana basta.

### 18 · Pesos `Aratako/Semantic-DACVAE-Japanese-32dim` — latente 128→32 e marca d'água contornável — **P2**
**Evidência.** Cartão do modelo: base `facebook/dacvae-watermarked`, destilação semântica WavLM, **latente comprimido para 32 dimensões**; UTMOSv2 (n=100, Emilia-YODAS japonês) original 2,2099 / dacvae-watermarked 2,2841 / 128-dim 2,4812 / **32-dim 2,4024**; conjunto privado 2,0322 / 1,8775 / 2,1629 / **2,1421**; licença declarada **MIT**; o exemplo do cartão **desliga a marca d'água** em duas linhas.
**Oportunidade.** Duas lições independentes: latente menor = treino mais barato de TTS downstream, e **marca d'água em VAE é contornável por API pública** — o que baixa o valor de proteção de marca d'água como argumento de segurança na nossa política de pesos.
**Produto.** Lia voz / Lia Model Lab (pausado).
**Recomendação.** REFERENCIA. Próximo teste: nenhum download agora; registrar a questão de política em aberto no handoff.

### 19 · Família `storytold` — `NOTICE` crescendo sobre licença permissiva — **P2**
**Evidência.** 14 fontes com `NOTICE`/`ATTRIBUTION` alterados no intervalo: `photocraft` (+35, e `LICENSE-DE-MORPHY.txt` **adicionado** +457), `filmcraft` (+117), `figcraft` (+36), `wordcraft` (+31), `craft-launcher` (+28), `materialcraft` (+25, ícones Phosphor +21), `vectorcraft` (+10), `texturecraft` (+10), `craft-anything` (+5).
**Oportunidade.** Não é mudança de licença do projeto — é **superfície de terceiros aumentando** sobre `MIT OR Apache-2.0`. Se formos usar qualquer output dessas ferramentas como referência de interface, a atribuição acompanha.
**Recomendação.** REGISTRAR_RISCO_DE_PROVENIENCIA. Próximo teste: contar os itens de terceiros de `photocraft` e definir política de atribuição da casa.

### 20 · `danielgatis/rembg` v2.0.93 — a correção do advisory já está disponível há 11 releases — **P3**
**Evidência.** Pino → HEAD, 5 commits, v2.0.93 (2026-12-15), corpo lido (watch mode seguindo renomeação de imagens, expansão de `$HOME`, rejeição de `--extras` inválido). A PR #29 registrou o advisory GHSA-5xrj-892h-hqc3 corrigido em 2.0.82.
**Oportunidade.** Fecha a pendência da PR #29 com um fato novo: a correção do advisory é a **2.0.82** e o release mais novo é o **v2.0.93** (2026-12-15, 11 números de patch acima), publicado após o nosso pino — o gate documental se resolve conferindo qual versão a casa efetivamente usa, sem investigação adicional.
**Recomendação.** ATUALIZAR_REFERENCIAL / fechar o gate da PR #29.

---

## Duas linhas que a casa deveria abrir por causa desta rodada

- **Protocolo de checagem** (`DR-0026`): releases comparados **à data do pino**, não à data da última coleta; contagens com teto de API sempre marcadas como piso; base alternativa declarada para fontes sem pino; e separação explícita entre triagem e caminho de parecer de direitos.
- **Índice em trânsito** (sem criar camada nova): `LR-AGENT-021` **existe**, na **PR #20** ([`jcode/REPORT.md` na PR #20](https://github.com/BloomRX/Lia-Research/blob/01cf0f0ef4bbfe128e7eabb4378b1e79be995f46/repositories/jcode/REPORT.md), `DOCUMENTED/STATIC_REVIEW_ONLY/ADAPT`, MIT na raiz) — só não está na main porque a PR continua aberta, e quem a reusa é a PR #22 (`LR-CMP-009`). A fonte é **`1jehuang/jcode`**, com dois fatos novos desta rodada: o pino da PR #20 (`0cc049e7`, 2026-12-14T07:06:18Z) foi **superado pelo v1.8.0 onze minutos depois** (2026-12-14T07:17:58Z), seguido do v1.9.0 (12-15T13:06:10Z); e o HEAD de hoje é `38403b9e9f` (17/12), com **252 commits** à frente do pino segundo a PR #29. Pinar projeto ativo sem registrar a janela de release é como o pino envelhecer em minutos. Corrigi também a minha confusão anterior com `JCodesMore/ai-website-cloner-template` (outro objeto, citado em `comparisons/SKILL-GATE-COMPARISON.md`).
