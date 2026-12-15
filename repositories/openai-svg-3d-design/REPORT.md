# SVG & 3D Design, Codex e Blender — investigação P0 de autoria de modelos e animações

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-060` |
| Nome | OpenAI SVG & 3D Design |
| Tipo | Plugin distribuído pelo diretório oficial de Codex |
| Fonte oficial | https://chatgpt.com/plugins/Plugin_13c5903473e081919917a1070fad1dd1 |
| Responsável | OpenAI |
| Versão analisada | Documentação pública, amostras editoriais e posts observados em 2026-12-13. Versão do pacote indisponível |
| SHA completo | — não determinado para o pacote |
| Proveniência do SHA | **INCOMPLETA_ORGANIZACAO** · o pin do marketplace ancora a busca e não identifica o plugin |
| HEAD atual | INDISPONÍVEL · versão do pacote não observada |
| Upstream conferido | 2026-12-13 · guia, diretório, marketplace público, CLI local e fontes sociais |
| Categoria | Autoria de assets por agentes, modelagem, retarget e animação |
| Projetos beneficiados | Lia Avatar Core, 2D e 3D, Forge, Waifu, Studio e jogos |
| Licença | **NOASSERTION para pacote, Skills, scripts e exemplos.** Serviço, insumos e saídas têm escopos próprios |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **REFERENCE_ONLY** · ferramenta de produção opcional, sujeita a inventário, licença e ensaio isolado |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-13 |
| Última verificação | 2026-12-15 · atualização Tsui v0.10; inventário do plugin permanece no pin anterior |
| Próxima revisão | 2027-01-13 ou quando houver acesso ao pacote |
| Confiança | Alta para páginas, frames amostrados e código interno lido. Inventário do plugin, generalização e benchmark pendentes |

## 1. Parecer P0

O guia mostra referências de GPT Image, SVG editável e animável por JavaScript e construção de cenas 3D com GPT-6.2 Astra. Hajime Tsui publica um personagem filmado de vários ângulos e visualizações de uma dança com e sem esqueleto sobreposto. Esses exemplos sustentam uma bancada de autoria no Blender seguida de validação pelo Forge. A contribuição do plugin e a qualidade dos arquivos ainda precisam do [ensaio pareado](../../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md). [Guia OpenAI][guide] · [Modelo apresentado][vrmpost] · [Comparação de poses][posespost]

## 2. Conteúdo, Skills e scripts

| Evidência | O que foi observado | Alcance |
|---|---|---|
| Guia público | **CONFIRMED** que a OpenAI apresenta uma Skill para referência visual, curvas SVG, ícones, 3D editável e direção de arte de jogos. Oferece exemplos com e sem a Skill | O guia usa GPT-6.2 Astra. Capacidade de obter malha de deformação, pesos ou VRMA não está demonstrada por estes exemplos. [Guia][guide] |
| Diretório e manifesto público | O guia aponta para o ID oficial. A página pública devolveu um shell HTML. A busca no diretório e os dois manifestos de `openai/plugins@31d70cc1` não expuseram a entrada exata | O comando de listagem do Codex 0.172.0-alpha.2 reportou HTTP 451 no catálogo remoto e não encontrou pacote local correspondente. O número/nome das Skills, scripts, dependências, hooks, MCP, permissões e licença do pacote seguem indisponíveis. [Entrada][plugin] · [Marketplace público][market] · [Manifesto público][marketjson] |
| SVGs do guia | **CONFIRMED** por inspeção XML inerte. Com Skill, 501.288 B, 415 elementos `path` e 107 `use`. Sem Skill, 1.698.741 B, 5.695 `path` e zero `use`. Ambos têm zero elementos `image` e `script` e nenhum aviso explícito de licença no XML | Comparação editorial sem controle de modelo, prompt, amostragem ou tempo. Os números informam a estrutura dos exemplos. [Com Skill][svgwith] · [Sem Skill][svgwithout] |
| Blender | **REPORTED** por Tsui o uso do plugin com Blender. Scripts `bpy` gerados por Codex são uma rota de autoria a ensaiar | Não se confirmou add-on, ponte MCP, código `bpy` incluído no pacote ou exportador VRM/VRMA fornecido pelo plugin. Separar scripts produzidos em uma sessão dos scripts fornecidos pelo plugin. [Workflow][workflowpost] · [Blender CLI 4.3.2][blendercli] |

## 3. Licenças por artefato

Atribuição de direitos sobre a própria saída nos termos OpenAI opera na relação com a OpenAI e depende do contrato aplicável. Arte de entrada e de terceiros, demos, fontes, marcas, personagens e scripts têm escopos próprios. O Blender é GPL e sua licença distingue a aplicação das obras produzidas. Revisar termos do plano, notices e licenças do pacote antes de uso ou distribuição. Os SVGs amostrados têm SHA-256 `623b4dbe6017ad11de173180a38b29ec0ad33dc2264783fafa0ad818cb69bebd` (com Skill) e `c83ccf5edc07b4e6c897ed4934800e5b4c1ea20fbe2f278da554493a1f447c07` (sem Skill). Os exemplos ficam referenciados por link. [Termos OpenAI][terms] · [Termos de serviços][business] · [Licença Blender][blenderlicense] · [Revisão](../../agents/REVIEW-PROTOCOL.md)

## 4. Instalação por perfil

Na rodada posterior, abrir a aba Plugins no desktop ou `/plugins` no CLI de bancada. Conferir publicador OpenAI, ID e versão. O comando documentado pelo `--help` aceita o seletor `PLUGIN@MARKETPLACE`. Usar o seletor que o catálogo efetivamente listar e reabrir a sessão. O ID da URL não foi validado como seletor. `--profile` sobrepõe configuração e por si só não isola conta ou cache. Para o teste, separar ambientes autorizados com e sem plugin e registrar a configuração efetiva de cada sessão. [Plugins][plugins] · [Perfis Codex][config]

Se os termos e o perfil permitirem leitura dos arquivos instalados, registrar manifesto, Skills, scripts, assets, licenças, hooks, MCP, subprocessos e rede, com hash por arquivo. Conservar somente o escopo permitido para execução na bancada. Se pacote ou origem continuarem indisponíveis, suspender o braço com plugin e manter o controle sem plugin. [Estrutura de plugins][buildplugins] · [Protocolo](../../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md)

## 5. Quatro vistas → Blender → GLB/VRM

- **Alegação.** O autor pede quatro vistas a partir da arte e modelagem via Blender. Relata a criação de VRM com o plugin sem TRELLIS ou Tripo. Não há acesso ao script, prompt integral, modelo, logs, tokens, topologia, licença da arte ou evidência de revisores independentes. [Workflow][workflowpost] · [Relato VRM][vrmpost]
- **Vídeo observado.** No clipe de 25,216 s, uma personagem estilizada com cabelo, acessórios e roupa aparece de frente, de costas e de ângulos oblíquos. A aparência em múltiplos ângulos é verificável. Vídeo não permite inspecionar UV, pesos, joints, expressões ou conformidade VRM. [Vídeo][vrmpost]
- **Roteiro Lia.** Congelar arte própria e vistas ortográficas coerentes com pose, escala e convenção esquerda/direita. Criar script reaplicável, arquivo Blender editável e GLB. Um revisor independente recebe renders cegos de ângulos fixos e marca desvios de silhueta, interseções e materiais. As iterações de correção voltam ao mesmo conjunto de vistas. Auditar topologia de deformação, rig, pesos, morphs e expressões antes de converter pelo fluxo GLB→VRM do Forge. Esse fluxo preserva dados existentes e recebe mapa humanoide. [Preparação VRM do Forge][rigvrm] · [Protocolo](../../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md)

## 6. 32 poses → esqueleto → rig de destino → VRMA

- **Alegação.** Tsui relata um VRMA de dança feito com GPT-6.3 Astra no esforço Max, plugin e Blender. Outro post descreve 32 imagens de poses-chave, extração de esqueleto, reconstrução no rig e verificação de fidelidade. A legenda disponível termina no início da etapa 5. Detector, intermediárias, contato, inércia, centro de massa, logs e custo permanecem sem confirmação. [Dança inicial][dancepost] · [32 poses][posespost]
- **Vídeos observados.** O clipe de dança de 36,565 s apresenta frontal, perfil e costas. Os dois anexos do post de poses, com 17,482 s e 37,082 s, têm avatar e painel lateral de referência. O primeiro sobrepõe linhas e pontos de esqueleto. Os clipes não quantificam correspondência por pose, contato nem continuidade da exportação. A inspeção amostrou frames dos streams públicos e o oEmbed oficial sustenta autoria e data. [Dança][dancepost] · [Comparação][posespost]
- **Roteiro Lia.** Fixar matriz de câmera, tempos, IDs e confiança dos landmarks. Comparar reprojeções isoladas antes de interpolar. Retarget com pose de repouso, eixos e comprimento dos ossos explícitos. Conservar contatos de apoio, corrigir raiz e pelve e aliviar a ativação da restrição na entrada/saída. A validação inclui pontos intermediários retidos, centro de massa com proxies, continuidade de quaternions e aceleração em transições. Exportar VRMA pelo Forge e conferir um segundo consumidor. [Exportação VRMA][vrma] · [Protocolo](../../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md)

| Alternativa local | Aplicação e limite |
|---|---|
| MediaPipe Pose CPU, RTMPose pequeno via ONNX e OpenCV Zoo | Comparar confiança em landmarks com arte estilizada e pés ocultos. O corpo pode usar MediaPipe ou RTMPose. Detectores OpenCV complementam regiões específicas. Troca esquerda/direita, baixa confiança e membro oculto precisam de rótulo e anotação manual. Fixar licença dos pesos e backend. [MediaPipe][mp] · [RTMPose][rtm] · [OpenCV Zoo][zoo] |
| Triangulação e ajuste robusto | Vistas calibradas da mesma pose permitem triangular juntas confiáveis. Cenários com uma imagem ou vistas inconsistentes exigem ajustar reprojeção com priors de comprimento, limites e opção de anotação de profundidade. Identificar degenerescência da câmera ou regiões ocultas. [OpenCV calib3d][opencv] · [SciPy least squares][scipy] |
| Retarget e IK | Começar com `retargetBoneMotion` do Forge e constraints de IK de dois ossos do Blender. Fixar polos e limite de extensão. ozz é candidato externo de IK/blending para uma futura decisão de runtime. A implementação Forge observada não confirma foot lock. [Retarget][retarget] · [IK Blender 4.3.2][blenderik] · [Handoff](../../cross-project/lia-avatar/HANDOFF.md) |
| Apoio, equilíbrio e continuidade | Anotar janelas por pé, ancorar em mundo, corrigir pelve, estabilizar joelho e blend de entrada e saída. Medir deriva tangencial, penetração, altura e tempo de apoio. Projeção do centro de massa sobre base de apoio vale em poses quase estáticas. Usar curvas contínuas, velocidade e jerk como métricas de transição, sem inferir força real. [Protocolo](../../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md) |

## 7. Fronteiras no ecossistema

| Componente | Capacidade observada | Uso proposto |
|---|---|---|
| Forge | Plano de workflow Blender, auditoria de deformação, validação Khronos, GLB humanoide→VRM, retarget e exportação VRMA. VRMA grava mapa humanoide, rotações e translação de quadril. Expressão animada/look-at não estão presentes no exportador lido | Blender produz fontes editáveis em bancada. Forge valida e conserva direitos, versões, mapa de rig e poses. O consumidor verifica o resultado e mantém a rota VRM existente. [Blender][blenderplan] · [Auditoria][deform] · [Validador][gltf] · [VRMA][vrma] |
| Studio | App Server Codex, configuração validada, escolha de modelo/esforço, telemetria e limites. O pin exige hooks, plugins e apps desligados | O braço com plugin tem bancada autorizada e separada. Studio pode receber artefato e recibo pelas admissões vigentes. Qualquer alteração da política exige decisão do produto. [Transporte Codex][studiotransport] · [Orçamento][budget] |
| Agent Hub | Grants, descoberta de capacidade, requisição idempotente, lote supervisionado, controle de contexto e recibo | Reutilizar a infraestrutura existente se houver aprovação futura. O recibo carrega identificadores e hashes. A ferramenta de produção fica fora do runtime compartilhado. [Contrato][hub] · [Medições][hubm3] |
| Avatar Core, 2D, 3D e Waifu | O radar anterior concentra componentes de render, pose e voz. A implementação do carregador VRM do Stage do Lia-Project foi conferida no pin. Waifu consta aqui como consumidor planejado | Compartilhar manifestos, sinais e versões da instalação. Fonte e autoria ficam no Forge. Derivados validados seguem para playback. Em 2D, SVG e camadas podem apoiar arte/recorte. Malha, keyforms, máscara e Glue precisam de autoria e validação próprias. [Stage][stage] · [Handoff](../../cross-project/lia-avatar/HANDOFF.md) |

## 8. Modelos e ordem de esforço

- **Controle local.** Automatizar câmeras, reprojeção, métricas, estrutura e exportador com a mesma entrada própria. O braço base não depende de GPT Image, TRELLIS, Tripo, CUDA, ROCm ou APIs pagas.
- **Sol e Astra.** Usar GPT-6.2 Sol baixo/médio quando disponível para scripts pequenos, recibos e defeitos mecânicos. Fixar GPT-6.2 Astra médio como baseline de autoria visual com e sem plugin, pois é a versão do guia. Comparar GPT-6.3 Astra médio e alto com a mesma tarefa quando o perfil os expuser. [Sol][sol62] · [Astra 6.2][astra62] · [Astra 6.3][astra63]
- **Max.** A ficha de `gpt-6.3-astra` inclui `max` como esforço fixo. O catálogo também descreve modos persistente e Ultra. Usar Max por uma rodada delimitada para falha persistente de anatomia, deformação em juntas ou ambiguidades de retarget, com comparação cega e orçamento de tokens explicitado. Registrar o modelo/esforço realmente disponível. [Astra 6.3][astra63] · [Modelos Codex][models]

## 9. O que foi reproduzido

Foram reproduzidas a consulta a fontes oficiais, a inspeção XML das duas amostras, a recuperação das legendas via oEmbed, a decodificação local de frames dos quatro vídeos e a inspeção do código interno nos pins. A produção dos modelos, a execução da Skill, a extração de esqueleto e a exportação de VRMA do caso do autor ficaram sem reprodução.

## 10. Encaminhamento

O [protocolo](../../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md) contém critérios de qualidade, tempo, tokens, RAM e VRAM para bancada Windows/RX 580. A execução fica para depois de C2/C3, com propriedade e direitos conferidos. [Handoff consolidado](../../cross-project/lia-avatar/HANDOFF.md) · [DR-0024](../../decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md) · [DR-0025](../../decisions/ACCEPTED/DR-0025-MOTOR-PROPRIO-DO-FORGE.md)

## 11. Atualização P0 · autoria direta em C++ de Hajime Tsui, v0.10

**Fonte e escopo.** A publicação de 15/12/2026, 13:57:37 UTC, identifica a versão 0.10 e dá três entradas ao agente: diretório de entrega, rosto frontal em alta resolução e ficha com quatro vistas. O post que ela cita documenta a divulgação imediatamente anterior. O fluxo de autoria direta em C++ já aparecia em publicação anterior do mesmo autor. Este delta pertence ao braço C++ da matriz F01 e preserva a comparação com Forge nativo, Blender e Blender com SVG & 3D Design. [Publicação v0.10][tsui010] · [Post citado][tsuipre] · [Referência anterior em C++][tsuicpp] · [Fechamento da Missão 07][mission07]

| Nível de evidência | O que foi verificado |
|---|---|
| Documento público inspecionado | O oEmbed oficial confirma a publicação e a introdução. A leitura integral do campo `text` da captura pública complementar confirma as 14 fases. SHA-256 UTF-8 desse campo completo `eddc348123abbf01731bf106698ddf98f5c994059b64e15f9da8d3f8bc980953`. Abrange a introdução e o prompt. [oEmbed][tsuioembed] · [Captura complementar][tsuicapture] |
| Demonstração inspecionada | A folha de contato do vídeo exibe rosto de frente e em elevação, cabelo visto por trás, variação da boca e figura de corpo inteiro. `ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration,size -of compact clip.mp4` confirmou 1126 × 846, 42,767 s e 7.246.405 bytes. SHA-256 `238d6360fdf9cc46138ebbda2244d902492892a658eaa0c8ad7883ae95762446`. Amostragem `ffmpeg -i clip.mp4 -vf 'fps=1/6,scale=256:-1,tile=4x2' -frames:v 1 contact.png`. [Vídeo publicado][tsuivideo] |
| Resultado relatado | O autor relata um único teste em Codex Cloud com GPT-6.3 Astra:Max e entrega em GLB. A nota S para brilho dos olhos e as notas A/B por região vieram da avaliação do próprio modelo. O vídeo permite avaliar a aparência apresentada. O arquivo, o rig, o C++ e o rebuild seguem sem inspeção. VRM 1.0, física automática de cabelo, tracking, custo e desempenho na RX 580 seguem sem validação. O texto admite sessões acima de 6 h; duração efetiva, tokens e esforço de revisão independente são `not_reported`. [Publicação v0.10][tsui010] |

### Deltas das 14 fases

| Fases | Técnica proposta por Tsui | Aplicação seletiva no Lia |
|---|---|---|
| 1–2 · análise e estrutura editável | Medir as referências. Construir volumes com seções interpoladas, contornos com splines e cabelo com mechas independentes. Conservar fonte reeditável | Agente ou artista resolve inconsistências entre vistas e define seções, contornos e massas. Forge pode amostrar as curvas, gerar superfícies e conferir costuras, orientação, densidade, UV e reconstrução das regiões. A prova deve medir se a topologia continua deformável e tolera edição |
| 3–6 · rosto, volume, cabelo, corpo e roupa | Proteger o rosto frontal. Ajustar volume das bochechas, mandíbula e boca sob ângulos altos. Refinar cabelo, roupa e acessórios separados | O agente compara anatomia, expressão neutra, estilo e identidade. Forge mede landmarks projetados, silhuetas, costuras, interseções e deltas das regiões protegidas. Volumes ocultos permanecem hipóteses de autoria até revisão |
| 7–8 · inspeção, expressões e movimento | Reabrir a exportação, capturar vistas combinadas de yaw/pitch, orbitar e exercitar expressão, visemas e movimentos | Usar a auditoria de deformação e o validador glTF existentes no Forge. O consumidor Avatar reabre o mesmo hash e registra o que renderiza. Agente julga deformação facial, leitura da expressão, clipping e deformações estranhas durante o movimento. [Auditoria][deform] · [Validador][gltf] · [Carregador VRM do Stage][stage] |
| 9–10 · revisão independente e simulação de aceite | Obter avaliações sem acesso à autoavaliação. Simular uma revisão exigente de usuário | Separar a autoria da avaliação e entregar aos revisores imagens, fixture e rubrica sem identificação de braço/modelo. O aceite da identidade oficial continua com o responsável pela arte |
| 11–12 · seleção de versões e rubrica | Comparar com câmera, luz, resolução e expressão idênticas. Manter a melhor versão por região e justificar S/A/B/C com evidência | Registrar baseline aceito, diferenças e impacto em regiões adjacentes. Conservar versões completas e revisar dependências antes de combinar regiões. A rubrica S/A/B/C documenta defeitos e evidências por região/vista. Somente o critério de aceite calibrado na bancada decide promoção |
| 13–14 · validação, rebuild e entrega | Reconstruir, exportar novamente, verificar o pacote e entregar GLB, fonte, viewer offline, comparativos e histórico | Forge verifica manifesto, dependências, hashes, reexportação, relatório de estrutura e diferença visual do arquivo reaberto. Reusar consumidor existente onde ele cubra o teste, inclusive o controle offline. Um rebuild com bytes diferentes precisa explicar a variação e repetir os gates estruturais e visuais |

### Rota para Lia VRM e limites de reutilização

Começar em M1/M2 e usar cópia de trabalho das fichas oficiais aprovadas da Lia após o primeiro gate. Vincular versão, hash, pose e direitos no manifesto. Fonte, âncoras e revisão ficam no Forge. A avaliação do derivado cabe ao Avatar 3D pelo contrato de rig e reprodução já previsto. A exportação GLB recebe um gate próprio. A promoção a VRM 1.0 passa pelo conversor humanoide existente e pelas verificações de rig, morphs, materiais e reprodução descritas na [bancada](../../cross-project/lia-avatar/experiments/codex-blender/PROTOCOL.md#extensão-f01--autoria-direta-e-regressão-por-região). [Contrato GLB→VRM][rigvrm] · [Handoff Avatar](../../cross-project/lia-avatar/HANDOFF.md)

A maior contribuição é tornar comparáveis as revisões do rosto e preservar partes já aprovadas durante a correção. O Forge já cobre partes do plano de workflow, auditoria e exportação. Câmeras reprodutíveis do arquivo entregue, QA por região, render cego e checkpoints com hashes são deltas a testar. A autoria de anatomia e estilo, coerência das mechas, plausibilidade das regiões ocultas e decisão sobre reparos continuam dependendo de julgamento visual.

Na publicação e no texto lido não foi identificada licença explícita de redistribuição integral do prompt. Registrar link e paráfrase autoral. Exigir autorização para redistribuição integral e verificar separadamente os direitos de imagens, código, dependências e assets caso se tornem disponíveis. A captura e o vídeo foram usados na inspeção, com hashes registrados. [Publicação v0.10][tsui010]

[plugin]: https://chatgpt.com/plugins/Plugin_13c5903473e081919917a1070fad1dd1
[guide]: https://learn.chatgpt.com/guides/svg-3d-design
[plugins]: https://learn.chatgpt.com/docs/plugins
[config]: https://learn.chatgpt.com/docs/config-file/config-reference
[buildplugins]: https://developers.openai.com/plugins/build/plugins
[market]: https://github.com/openai/plugins/tree/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96
[marketjson]: https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/.agents/plugins/marketplace.json
[svgwith]: https://cdn.openai.com/devhub/docs/codex/svg-3d-design/tide-pool-with-skill.svg
[svgwithout]: https://cdn.openai.com/devhub/docs/codex/svg-3d-design/tide-pool-without-skill.svg
[terms]: https://openai.com/policies/terms-of-use/
[business]: https://openai.com/policies/services-agreement/
[blenderlicense]: https://www.blender.org/about/license/
[blendercli]: https://github.com/blender/blender/blob/v4.3.2/source/creator/creator_args.cc#L2650-L2670
[blenderik]: https://github.com/blender/blender/blob/v4.3.2/source/blender/blenkernel/intern/constraint.cc#L1429
[vrmpost]: https://x.com/hajimetwi3/status/2131531270819844483
[workflowpost]: https://x.com/hajimetwi3/status/2131734608668700809
[dancepost]: https://x.com/hajimetwi3/status/2131760961291981154
[posespost]: https://x.com/hajimetwi3/status/2131850615680811017
[tsui010]: https://x.com/hajimetwi3/status/2132837487890550820
[tsuipre]: https://x.com/hajimetwi3/status/2132812415146287487
[tsuicpp]: https://x.com/hajimetwi3/status/2132131703481360391
[tsuioembed]: https://publish.twitter.com/oembed?omit_script=true&url=https%3A%2F%2Fx.com%2Fhajimetwi3%2Fstatus%2F2132837487890550820
[tsuicapture]: https://api.vxtwitter.com/hajimetwi3/status/2132837487890550820
[tsuivideo]: https://video.twimg.com/amplify_video/2132836309211480064/vid/avc1/1126x846/UnY_zPQPl2BKTgeb.mp4
[mission07]: https://github.com/BloomRX/Lia-Research/blob/5e635eacf69ee585c51ae1aa8dbccae5fd955fc7/audits/MISSAO-07-FECHAMENTO-2026-12-13.md
[mp]: https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker
[rtm]: https://arxiv.org/abs/2303.07399
[zoo]: https://github.com/opencv/opencv_zoo
[opencv]: https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html
[scipy]: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html
[rigvrm]: https://github.com/BloomRX/Lia-Forge/blob/4fabdaf8e74adb2973a187058e56deb27e12cd8e/docs/RIGGED-GLB-VRM.md
[retarget]: https://github.com/BloomRX/Lia-Forge/blob/4fabdaf8e74adb2973a187058e56deb27e12cd8e/shared/forge-engine/mesh-retarget.mjs#L165
[vrma]: https://github.com/BloomRX/Lia-Forge/blob/4fabdaf8e74adb2973a187058e56deb27e12cd8e/shared/animation/vrma.mjs#L90-L126
[blenderplan]: https://github.com/BloomRX/Lia-Forge/blob/4fabdaf8e74adb2973a187058e56deb27e12cd8e/electron/blender-workflow-plan.cjs
[deform]: https://github.com/BloomRX/Lia-Forge/blob/4fabdaf8e74adb2973a187058e56deb27e12cd8e/shared/forge-engine/mesh-deform-audit.mjs
[gltf]: https://github.com/BloomRX/Lia-Forge/blob/4fabdaf8e74adb2973a187058e56deb27e12cd8e/scripts/validation/khronos-gltf.mjs
[studiotransport]: https://github.com/BloomRX/Lia-Studio/blob/c653bb5494a84b42bab8d6c1fcd2431370bbfff2/app/lia/codex_transport.py#L296-L317
[budget]: https://github.com/BloomRX/Lia-Studio/blob/c653bb5494a84b42bab8d6c1fcd2431370bbfff2/app/lia/agent_budget.py
[hub]: https://github.com/BloomRX/Lia-AgentHub/blob/c2676a94f06ab91e66135233f892f613389c45a6/docs/architecture/SUPERVISED-EXECUTION-V1.md
[hubm3]: https://github.com/BloomRX/Lia-AgentHub/blob/c2676a94f06ab91e66135233f892f613389c45a6/docs/operations/M3-OTIMIZACOES-MEDICAO.md
[stage]: https://github.com/BloomRX/Lia-Project/blob/0e1a3bf0992f174c2760c33f9c70dcc54dd9a638/lia/stage/src/renderer/avatar-view.js
[models]: https://learn.chatgpt.com/docs/models
[astra63]: https://developers.openai.com/api/docs/models/gpt-6.3-astra
[astra62]: https://developers.openai.com/api/docs/models/gpt-6.2-astra
[sol62]: https://developers.openai.com/api/docs/models/gpt-6.2-sol
