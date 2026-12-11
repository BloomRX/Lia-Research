# Pacote de transferência acionável — Forge (M1), Studio e Agent Hub (M3) · 2026-12-11

| Campo | Valor |
|---|---|
| Data | 2026-12-11 |
| Autor | sessão M6 Research |
| Base | Lia-Research `arena/7cf9c65e-lia-research` após o merge das PRs #4 e #5 (`4b3557f`) |
| Consumidores | executores de M1 (Lia-Forge, `origin/main` `3d6f8a3`), M3 (Lia-AgentHub, `origin/main` `7dcf10b`) e Studio (`origin/main` `e840f8e`) |
| Natureza | recomendação com evidência. Não autoriza adoção nem altera código dos produtos (README, regra 7) |

Leia só a seção do seu destino. Cada linha diz o que adotar, onde no código, licença, risco e o teste de aceite. A pesquisa de origem está no link de cada linha. Regras fixas: DR-0024 (consolidar, sem app/serviço novo), DR-0025 (motor próprio do Forge; alvo Windows 11, RX 580, 16 GB, sem CUDA), CI local-first e custo zero. A [atualização de 2026-12-10](TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) continua válida para os gates por produto.

## 1. Forge (M1)

### 1.1 Exportação: GLB é a rota primária; FBX ASCII sai do caminho crítico

O FBX ASCII falhou no M1. A pesquisa já trata FBX como formato **legado por adaptador** e GLB como rota de entrega ([Fundamentos gráficos](../cross-project/forge-engine/docs/FUNDAMENTOS-GRAFICOS.md), seção *Intercâmbio por destino*; [mapa de capacidades](../cross-project/forge-engine/docs/MAPA-CAPACIDADES.md), linha *Interoperabilidade editável*: primeira produção = SVG, PNG, GLB e WAV, demais formatos por consumidor).

| Adotar | Onde no Forge | Licença | Risco | Teste de aceite |
|---|---|---|---|---|
| **Khronos glTF-Validator** como oráculo independente de todo GLB exportado | `shared/model3d/glb.mjs`, `shared/adapters/forge-mesh-export.mjs`, `scripts/validation/mesh-glb-three-consumer.mjs` | Apache-2.0 (repositório `KhronosGroup/glTF-Validator`, conferido por API em 2026-12-11; tag mais recente `2.0.0-dev.3.10`) | Ferramenta externa ao runtime; fixar versão e hash | Zero erros no relatório do validador para os GLB de `examples/production/`; um GLB com accessor corrompido de propósito deve gerar erro, não aviso |
| **three.js** (`LR-STUDIO-013`) como consumidor de reabertura (já usado) | `scripts/validation/mesh-glb-three-consumer.mjs` | MIT | Atualizar só quando regressão suportada justificar (PR #4) | Reabrir GLB e conferir contagem de nós, skins, morph targets e animações contra o manifesto exportado |
| **ufbx** só se um consumidor exigir FBX: leitor independente para provar o que o Forge escreve, ASCII ou binário | adaptador opcional fora do caminho crítico | dupla, MIT **ou** domínio público (texto do `LICENSE` do repositório `ufbx/ufbx`, lido por API em 2026-12-11; a API marca NOASSERTION por ser dupla) | C; exige build próprio ou CLI de validação. O SDK Autodesk FBX tem licença própria e não foi avaliado | Arquivo FBX ASCII escrito pelo Forge é lido pelo ufbx com a mesma contagem de ossos, unidades e ordem Euler declaradas; falha de leitura bloqueia a exportação FBX, não a GLB |
| **meshoptimizer** para LOD e compressão derivados | `shared/forge-engine/` (derivados de malha) | MIT (citado em Fundamentos gráficos) | Derivado nunca substitui a fonte | Erro visual e de UV/skin medido por LOD em câmeras fixas |

### 1.2 VRM e VRMA

| Adotar | Onde no Forge | Licença | Risco | Teste de aceite |
|---|---|---|---|---|
| **VRM Add-on for Blender** (`LR-FORGE-029`, único `DIRECT_INTEGRATION_CANDIDATE` do catálogo) como verificador externo de ida e volta | `scripts/validation/windows-rigged-glb-vrm.mjs`, `scripts/validation/windows-blender-sparse-vrm.mjs` | MIT **ou** GPL-3.0-or-later no manifesto fixado, com avisos de componentes ([ficha](../repositories/vrm-addon-blender/REPORT.md)) | Blender como processo externo; nada linkado ao Forge | Exportar `examples/production/robo-pendulo.vrm`, reimportar no add-on e conferir humanoide, expressões e spring bones sem perdas não declaradas |
| **three-vrm** (`@pixiv/three-vrm`) como consumidor de VRM 1.0 e VRMA | `shared/model3d/rigged-glb-vrm.mjs`, `shared/model3d/vrm-expression-input.mjs`, `shared/model3d/vrm-humanoid-input.mjs` | MIT (API, 2026-12-11; release `v3.6.1` de 2026-12-01). Atenção ao pin "jaula de minor" registrado em [Forge INDEX](../projects/lia-forge/INDEX.md) | Mudança de minor em `three-vrm-materials-mtoon` | Clipe VRMA exportado toca no three-vrm com as mesmas rotações de osso humanoide (erro angular máximo registrado) e root motion conforme a política declarada |
| Especificação `VRMC_vrm_animation-1.0` como contrato de VRMA | `shared/animation/gltf.mjs`, `shared/animation/package.mjs` | O repositório `vrm-c/vrm-specification` não declara licença na API (NOASSERTION/none); é especificação de formato, não código a copiar | — | Validar o JSON da extensão contra o schema publicado |

### 1.3 BVH, retargeting e animação

| Adotar | Onde no Forge | Licença | Risco | Teste de aceite |
|---|---|---|---|---|
| BVH com **dialeto explícito** (eixos, ordem Euler, unidade, frame time) declarado no manifesto | `shared/animation/pipeline.mjs`, `scripts/animation-pipeline.mjs`, `docs/animation-motion-v1.schema.json` do Forge | — (formato) | BVH sem dialeto é ambíguo; não reparar sem evidência | Ida e volta BVH → modelo → BVH com erro angular por junta abaixo do limite fixado; mudar a ordem Euler declarada deve mudar o resultado, provando que o campo é lido |
| **Ozz Animation** para amostragem e blending de runtime | futuro runtime de animação | MIT (`LICENSE.md` do repositório, lido por API) | C++; integração por WASM ou binding ainda não ensaiada | Mesmo clipe amostrado em dois FPS com erro de reamostragem registrado |
| `motion2mixamorig` (`LR-FORGE-041`) só como referência de mapeamento de esqueleto | — | Apache-2.0 próprio; GVHMR e SMPL-X **não comerciais** ([ficha](../repositories/motion2mixamorig/REPORT.md)) | Pesos e modelos de corpo vedam uso comercial | Nenhum peso ou modelo SMPL-X no Forge |
| Invólucro "valida antes de escrever" do `animama-avatar-converter` (`LR-FORGE-024`) | `shared/adapters/rigged-glb-vrm.mjs` | MIT ([ficha](../repositories/animama-avatar-converter/REPORT.md)) | — | Entrada inválida é recusada antes de qualquer arquivo ser gravado |

### 1.4 Rigging, skin, física e materiais

| Adotar | Onde no Forge | Licença | Risco | Teste de aceite |
|---|---|---|---|---|
| Critérios de skin do mapa: pesos finitos, soma no intervalo, limite de influências; linear blend como piso de intercâmbio glTF | `shared/forge-engine/mesh-rig.mjs`, `tests/forge-mesh-rig.test.mjs`, `tests/forge-mesh-skin-transfer.test.mjs` | — | — | Fixture com vértice sem peso e outra com cinco influências: ambas reprovadas com diagnóstico distinto |
| Física: **XPBD** para acessórios e cadeias; **Rapier** ou **Jolt** só depois de comparação fixada ([Física, animação e áudio](../cross-project/forge-engine/docs/FISICA-ANIMACAO-AUDIO.md)) | `shared/forge-engine/mesh-physics.mjs`, `tests/forge-mesh-physics*.test.mjs` | Rapier Apache-2.0, Jolt MIT (segundo o documento de pesquisa) | Nenhum motor escolhido para distribuição; add-ons Blender de jiggle/wiggle (`LR-FORGE-027`, `-035`, `-042`, `-043`, `-044`) são GPL e só servem de referência de comportamento | Passo fixo, ausência de NaN, penetração abaixo do limite e mesmo hash de trajetória em duas execuções no mesmo host |
| Materiais: subconjunto PBR glTF; cor com OpenColorIO quando o pipeline justificar | `shared/forge-engine/mesh-material.mjs`, `tests/forge-mesh-material*.test.mjs` | OpenColorIO BSD-3-Clause (API, 2026-12-11) | Normal, metalness e roughness são dados, não cor | Render da mesma cartela sob duas luzes com diferença registrada; normal map nunca recebe transformação de cor |
| CSG: oráculos de contato por face, aresta e vértice herdados do ensaio Forma/Sculta | módulos de geometria do Forge | Sculta GPL-3.0: só oráculos, nenhum código | — | Booleana com contato por aresta devolve dois componentes fechados; degenerada devolve erro tipado |

### 1.5 2D e 2.5D

| Adotar | Onde no Forge | Licença | Risco | Teste de aceite |
|---|---|---|---|---|
| Contrato de bundle com hashes e portões numéricos do `still2rig-psd` (`LR-FORGE-025`) | `shared/rig2d/core.mjs`, `shared/adapters/forge-raster-export.mjs` | MIT ([ficha](../repositories/still2rig-psd/REPORT.md)) | Backend e ativos com direitos separados | Bundle com um byte alterado é recusado; portão explica qual número falhou |
| Contrato de exportação em camadas do LangCore: uma camada por parte, `parts.json`, `parameters.json`, expressões (`LR-FORGE-053`) | `shared/rig2d/core.mjs` | Código AGPL-3.0-only na v1.1.0, arte CC BY-NC-ND 4.0: **reimplementar só o formato** ([ficha](../repositories/langcore-live2d-studio/REPORT.md)) | Cópia de código ou arte contamina o produto | PSD exportado relido em leitor independente com ordem, nomes, alfa e âncoras iguais à origem |
| Rota opcional para VTube Studio/Live2D via `langcore-vts-kit` + PSD2Live como processos externos (`LR-FORGE-054`) | adaptador opcional, desligado | kit MIT; PSD2Live GPL-3.0; Cubism Core proprietário ([ficha](../repositories/langcore-vts-kit/REPORT.md) §5) | Distribuir runtime Cubism ou carregar modelos arbitrários exige licença Live2D (Expandable Application) | Nenhum binário Live2D no repositório ou no pacote do Forge; a rota só roda com consentimento |
| Lip sync por envelope de áudio (VAD por ilhas, porta de ruído) | `shared/animation/pipeline.mjs` | Ideia de DSP; não copiar `audioLipSync.ts` (AGPL) | — | WAV sintético: boca fechada em todo frame de silêncio; desvio de alinhamento em ms registrado |
| Oráculos de atlas do Diorama e de composição do PhotoCraft (seed obrigatório, pivô, offset, halo, feather) | `shared/qa/spritesheet.mjs` | Diorama MIT; PhotoCraft MIT ou Apache-2.0 ([atualização de 10/12](TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10)) | — | Quatro quadros RGBA reconstituídos byte a byte; noise sem seed recusado |

## 2. Agent Hub (M3): envelope, folga, limite por item e seleção de contexto

### 2.1 Aritmética do envelope (achado desta rodada)

No contrato publicado (Hub `docs/architecture/SUPERVISED-EXECUTION-V1.md` e `docs/schemas/supervised-execution-v1.schema.json`): envelope de 524.288 bytes, texto de até 65.536 bytes por item e `submitBatch` com até 8 itens. Ocorre que **8 × 65.536 = 524.288**, exatamente o envelope. Um lote cheio de itens no limite nunca cabe, porque o JSON acrescenta chaves, IDs, grants e aspas. Além disso, o limite por item vale para o texto decodificado, enquanto o envelope mede a serialização: aspas e barras dobram de tamanho e caracteres de controle viram `\uXXXX` (6 bytes). Não há folga declarada.

| Adotar | Onde no Hub | Risco | Teste de aceite |
|---|---|---|---|
| Declarar em `discoverBatch` o orçamento efetivo do envelope (`maxEnvelopeBytes`) e uma folga reservada para a moldura, ou recalcular o limite por item em lote como `floor((envelope − moldura) / n)` | `src/lia_agenthub/adapters/supervised_execution.py` (`CONTEXT_MAX_BYTES`), `src/lia_agenthub/cli.py` (checagem de 524.288) | Mudar o contrato exige versão ou campo novo opcional; clientes v1 continuam válidos | (a) 8 itens ASCII de 65.536 bytes: recusa com código específico de tamanho **antes** de abrir transação; (b) 8 itens no limite efetivo anunciado: aceitos; (c) item com 10.923 caracteres de controle (65.538 bytes escapados): o diagnóstico distingue texto decodificado de envelope serializado |
| Recusar por tamanho antes de qualquer efeito: nada registrado, nenhum grant consumido | mesmo adaptador | — | Contagem de tarefas e grants idêntica antes e depois da recusa |

### 2.2 Seleção de contexto

| Adotar | Origem | Onde no Hub | Teste de aceite |
|---|---|---|---|
| Nunca cortar contexto por prefixo; projetar por requisitos declarados e preservar literalmente os sinais críticos | [ensaio de leitura seletiva](../cross-project/agents/experiments/context-projection/README.md): JSON completo 136.659 B; prefixo de 4.600 B perdeu os seis sinais e ficou inválido; projeção de 2.343 B manteve dez registros e os seis sinais | `skill read-context` (Hub `docs/operations/SKILL-CONTEXT-SELECTIVE.md`) e o host que monta o contexto | Fixture com seis avisos críticos: a projeção sob orçamento mantém os seis; excesso num campo crítico é recusado, nunca truncado |
| Cache de contexto chaveado por evidência e política: nota irrelevante não invalida; aviso relevante ou política nova invalida | mesmo ensaio | camada de leitura seletiva | Repetição acerta o cache; alterar a política gera cache miss |
| Validação incremental de Skills por hash e dependência, sem seguir symlinks/junctions, sem chamada de modelo na trilha offline | SkillEvaluator v1.4.0 (`LR-STUDIO-010`, Apache-2.0; ver [atualização de 10/12](TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10)) | `skill.validate` | Mudar schema ou pin força cache miss; junction no pacote é recusada |
| Campos de uso não reportados ficam `not_reported`, nunca zero | ai-memory (`LR-AGENT-011`, MIT) | recibos de lote | Recibo sem contagem de tokens do provedor exibe `not_reported` |
| Entrega com ACK único e sem reenvio de submit ambíguo | Plannotator (`LR-UI-002`) | `lookupRequest` e recuperação | Resposta perdida + `lookupRequest` devolve o mesmo `taskId`; submit repetido com outro texto → `conflict` |

**Lacuna declarada.** "Headroom" como produto ou biblioteca de compressão de contexto **não foi pesquisado** nesta base. Este pacote trata o termo como folga do envelope (§2.1). Se M3 se refere a uma ferramenta específica, falta pedido de pesquisa com o nome e o repositório.

## 3. Studio

| Adotar | Origem | Onde no Studio | Licença | Teste de aceite |
|---|---|---|---|---|
| Contrato de condução de avatar por agente: descoberta, clipe atômico, fila FIFO e interrupção, só em loopback e com credencial por sessão | LangCore v1.1.0 Agent Driver/MCP (`LR-FORGE-053` §7) | orquestração de agentes (sob contrato do Hub) | AGPL: só o desenho do contrato | Interrupção no segundo de três clipes: o terceiro não toca, recibo de cancelamento, zero chamadas fora de loopback |
| Brief de worker com pré-condições, consentimento antes de download e lista de verificações humanas pendentes | `vts-kit/AGENTS.md` (`LR-FORGE-054` §7) | briefs Alethe do Studio | MIT | Worker que pula uma etapa a reporta como PULADO |
| Separação de identidades de sessão e agente; retenção de anotações na limpeza | Parallel Code v6.0.1 (`LR-FORGE-022`, MIT) | coordenação de workers | MIT | Limpeza com anotação ilegível preserva o arquivo |
| Aprovação de gasto vinculada à ação e à estimativa exibidas; credencial no cofre, fora do renderer | `useapi/google-flow-api` (`LR-FORGE-052`, REFERENCE_ONLY) | fluxo de aprovação | MIT nos exemplos; serviço pago fora de escopo | Aprovação de uma ação não autoriza outra com estimativa diferente |

## 4. O que não transferir

Cubism Core ou SDK dentro de qualquer produto (licença proprietária; Expandable Application exige aprovação). Código, Skill ou arte do LangCore v1.1.0 (AGPL e CC BY-NC-ND). Pesos SMPL-X/GVHMR. Charakuru v2.0.0 (redistribuição e incorporação proibidas). Qualquer serviço que cobre (UseAPI, Google Flow).

Voltar: [Forge INDEX](../projects/lia-forge/INDEX.md) · [Studio INDEX](../projects/lia-studio/INDEX.md) · [Agent Hub INDEX](../projects/lia-agent-hub/INDEX.md)

## 5. Complemento Meng To · autoria de ambientes

Adendo sobre a revisão `f4ca86a` do Research, que já contém o pacote acima. O recorte é complementar após os gates atuais. Os caminhos de produto provêm do levantamento M1/M3 do mesmo pacote. O agente implementador deve conferir seu HEAD antes de escolher o ponto de integração. As tarefas podem usar fixtures próprias e branch isolada. A sessão responsável por cada frente mantém a ordem e o aceite. [Auditoria LR-FORGE-055](../repositories/mengto-skills/REPORT.md) · [Resultados](../cross-project/forge-engine/experiments/plan-to-level/resultados.json).

| Destino | Pré-condição, mudança e componente | Entrega verificável e decisão aberta |
|---|---|---|
| Forge M1 | Após os gates GLB, esboçar o contrato de planta sobre `shared/forge-engine/`, as revisões existentes, `shared/adapters/forge-mesh-export.mjs` e a reabertura em `scripts/validation/mesh-glb-three-consumer.mjs`. Prototipar fixture de dois cômodos antes da integração editorial | Provar geração determinística, estabilidade de IDs, override/âncora, conflito/órfão e rollback. Consumidor reabre o mesmo GLB. Validar schema, lugar na UX e formato de semântica antes de adotar |
| Studio | Após conciliar gates, receber o arquivo e recibo com a mesma revisão no workspace de projeto. Reusar execução supervisionada, relatórios e adaptador de engine. Ensaiar Godot, depois build/PIE Unreal em projeto sintético autorizado | Registrar hash, perfil físico, origem/destino, portas, resultado de interseção e caminho. Passar rota aberta, bloquear vão estreito e porta fechada, reabrir o snapshot e reproduzir. Decidir quando exigir NavMesh e quando permitir aviso. Unity fica como consumidor posterior |
| Agent Hub M3 | Em paralelo, carregar metadados e uma referência por vez em `skill read-context`. Usar `skill.validate`, autorização e recibo existentes. Rodar seleção com corpus público fixado, sem ativar skills de terceiros | Mesmo brief, permissões e modelo. Preservar todos os sinais críticos, licença, prioridade e origem, sem rede ou scripts na indexação. Comparar artefato, erros/chamadas/latência/tokens efetivos reportados. Medida de bytes local permanece separada |
| Desktop e Foundation P1 | Reusar visualização sob demanda, tokens e revisão de interação, após estabilizar o destinatário P0 | Revisão por teclado, tooltip acessível, fallback 2D e movimento reduzido. WIDE/COMPACT no mesmo snapshot visual. Confirmação humana antes de qualquer alteração de identidade ou superfície |

O plano segue DR-0024 e DR-0025. O Forge mantém autoria e o Studio valida no motor consumidor. Os jogos pausados ficam como consumidores futuros. Em Windows 11/Ryzen 5 5500/RX 580, registrar versão do importador, logs e captura da mesma revisão, tempo de importação, p95 de frame, RAM e VRAM se disponíveis. A aprovação de biblioteca, serviços e mídia exige direitos e validação próprios. A prova atual usa código sintético próprio e custo zero.
