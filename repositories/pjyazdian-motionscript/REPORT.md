# pjyazdian/MotionScript · semântica de animação esquelética

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-057` |
| Nome | pjyazdian/MotionScript |
| Tipo | pesquisa IROS 2025 e código Python para descrição de movimento |
| Fonte oficial | https://github.com/pjyazdian/MotionScript |
| Categoria | animação, indexação, edição assistida e validação semântica |
| Projetos beneficiados | Forge, Studio, Agent Hub |
| Versão analisada | main@69689d1 |
| SHA completo | `69689d135ce042c93a3e0112ee4cdd0f1a3dcc7d` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** |
| HEAD atual | `69689d135ce042c93a3e0112ee4cdd0f1a3dcc7d` |
| Upstream conferido | 2026-12-11 · HEAD igual ao pin. O README indica um LICENSE ausente da árvore |
| Licença | MIT declarada no README, com LICENSE ausente. Incorporação bloqueada. Dados e código derivado têm direitos próprios |
| Estado da pesquisa | PARTIALLY_TESTED |
| Resultado de execução | LOCAL_TESTS_PASS |
| Recomendação | **INDEPENDENT_REIMPLEMENTATION** de regras sobre juntas e fixtures próprias ou autorizadas |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-11 |
| Última verificação | 2026-12-11 |
| Próxima revisão | 2027-03-11 |
| Confiança | Alta para fonte e fixture própria. Reprodução acadêmica e generalização pendentes |

## 1. Método técnico

**Posecodes** descrevem uma relação num instante usando uma medida geométrica e seus limiares, por exemplo ângulo de articulação, altura, orientação ou proximidade. **Motioncodes** descrevem mudança, intensidade e intervalo. O extrator segue variações temporais das medidas e propõe janelas onde o sinal muda com magnitude/duração úteis. **Timecodes** expressam simultaneidade ou ordem entre janelas. Em seguida elegibilidade e agregação removem sinais fracos/redundantes, agrupam entidades e produzem frases por templates. Artigo e código contêm etapas com variação aleatória. Para auditoria e cache da Lia, manter o evento estruturado determinístico e derivar texto com versão/locale. Qualidades como intenção, emoção, contato e ação sobre objeto pedem evidência própria. [Artigo](https://arxiv.org/abs/2312.12634) · [Posecodes](https://github.com/pjyazdian/MotionScript/blob/69689d135ce042c93a3e0112ee4cdd0f1a3dcc7d/src/posecodes.py) · [Segmentação](https://github.com/pjyazdian/MotionScript/blob/69689d135ce042c93a3e0112ee4cdd0f1a3dcc7d/src/MS_Algorithms.py)

## 2. Execução do checkout

`captioning_motion.py` carrega dados, reconstrói juntas com `BodyModel`/SMPL+H, trata orientação e translação de raiz e chama `text2pose`. A árvore tem entradas para outros corpora e um script GPT de anotação separado. A extração conceitual de relações não requer chamada de LLM. O README menciona `requirements.txt` e `setup.py`, ausentes nesse pin. Há imports de `text2pose`, modelos e caminhos fixos que impedem tratar o checkout como ferramenta pronta. O README relata orientação frontal preenchida para parte de HumanAct12 sem ângulos de raiz recuperados. Retê-la como falta de dado, nunca como pose medida. [Código](https://github.com/pjyazdian/MotionScript/blob/69689d135ce042c93a3e0112ee4cdd0f1a3dcc7d/src/captioning_motion.py) · [Configuração e corpus](https://github.com/pjyazdian/MotionScript/blob/69689d135ce042c93a3e0112ee4cdd0f1a3dcc7d/README.md)

## 3. Direitos por recurso

| Recurso | Estado e destino |
|---|---|
| Código autoral do MotionScript | O README aponta para um LICENSE inexistente no pin. Cópia, adaptação e redistribuição de código ficam bloqueadas até confirmação da licença, titularidade e escopo. A sonda de regras da Lia é independente. [Declaração](https://github.com/pjyazdian/MotionScript/blob/69689d135ce042c93a3e0112ee4cdd0f1a3dcc7d/README.md#license) |
| PoseScript/text2pose | O código `text2pose` e o dataset upstream estão sob CC BY-NC-SA 4.0. O cotejo estático encontrou blocos coincidentes de `posecodes.py` além dos imports. As restrições e avisos do PoseScript continuam aplicáveis ao material derivado. [Licença](https://github.com/naver/posescript/blob/15c8958a7130e6fda225710249324d3b6f5a75de/LICENSE) · [Trecho MotionScript](https://github.com/pjyazdian/MotionScript/blob/69689d135ce042c93a3e0112ee4cdd0f1a3dcc7d/src/posecodes.py#L81) · [Trecho PoseScript](https://github.com/naver/posescript/blob/15c8958a7130e6fda225710249324d3b6f5a75de/src/text2pose/posescript/posecodes.py#L120) |
| HumanML3D | LICENSE de software MIT. Seus movimentos combinam AMASS e HumanAct12, com dados, subsets e anotações de outra origem. Direitos verificados por componente antes de qualquer reuso ou distribuição. [Licença de software](https://github.com/EricGuo5513/HumanML3D/blob/9176e8fb446b71c7d2a725eb5cf6fec1ae3b3c23/LICENSE) |
| AMASS e BABEL | Termos oficiais para fins não comerciais, com restrições de redistribuição. Fora da biblioteca comercial, SaaS, treinamento ou fixtures publicadas sem autorização separada. [AMASS](https://amass.is.tue.mpg.de/license.html) · [BABEL](https://babel.is.tue.mpg.de/license.html) |
| SMPL+H e human_body_prior | Pesos/modelos e biblioteca separados. A biblioteca upstream publica licença não comercial. Não presumir direito comercial sobre os modelos corporais do pipeline. [human_body_prior](https://github.com/nghorbani/human_body_prior/blob/6b883ecc3000697409a8caa2744523afe041e48a/LICENSE) · [Termos de SMPL+H](https://mano.is.tue.mpg.de/license.html) |
| Anotações, GIFs, checkpoints e exemplos | README MIT diz respeito ao código. Legendas derivadas de BABEL/HumanML3D, galerias e gerações experimentais precisam de cadeia de direitos própria. Nenhum integrou a prova |
| Bibliotecas gerais | PyTorch, NumPy, NLTK, Pillow, tqdm e matplotlib exigem verificar versões e avisos num eventual SBOM. Dados NLTK e modelos têm fichas próprias. O ensaio independente usa Python stdlib, SQLite e Blender externo |

## 4. Encaixe no Forge existente

No pin `3d6f8a3`, `shared/animation/pipeline.mjs` valida spec V1 com rig humanoide, quaternions, poses, timeline, transições, máscaras, tags autorais e direitos. `package.mjs` empacota spec, clip e glTF. `gltf.mjs` escreve alvos anatômicos e rotações locais. Esse glTF de rotações pode não conter bind offsets suficientes para medir movimento espacial. Primeiro combinar o clipe com o rig aprovado e obter juntas globais por FK. Retomar os gates de dialeto BVH, exportação GLB, VRM e VRMA já descritos. Manter as tags do artista. Saída sugerida é manifesto derivado `motion-events` no mesmo asset e revisão, ligado ao catálogo e painel/timeline, com versão de regra, rig/retarget profile, sample rate, escala, espaço, range, origem de frame, evento, medida, cobertura de joints e diagnósticos. [Pipeline](https://github.com/BloomRX/Lia-Forge/blob/3d6f8a3/shared/animation/pipeline.mjs) · [glTF](https://github.com/BloomRX/Lia-Forge/blob/3d6f8a3/shared/animation/gltf.mjs) · [Handoff vigente](../../audits/TRANSFER-PACKAGE-2026-12-11.md)

## 5. Adaptadores e formatos

| Entrada | Pré-condições e aceite |
|---|---|
| GLB/glTF animado | Carregar hierarquia, transforms de repouso, skin/rig e interpolation/tempo. Comparar juntas em espaço declarado e eventos nas mesmas janelas de keyframes. Clipes somente de rotações exigem rig alvo explícito |
| FBX | Declarar versão/dialeto, pivot, pre/post rotations, ordem, unidades, root motion, taxa de bake e offset do primeiro quadro. Reabrir em consumidor independente no Windows e validar frames/segundos, antes de qualquer correção |
| BVH | Ler canais/Euler, ordem de rotação, `Frame Time`, eixos, escala, offsets e sample range. Mapear juntas por perfil. A tag humanoide vem do perfil, sem confiar em igualdade de nome |
| VRM/VRMA | VRM fornece modelo e o mapeamento humanoide. VRMA fornece animação numa extensão glTF. Unir ambos e validar root motion, bind, expressões e os nós mapeados. Spring bones dependem de simulação separada |
| Unreal | Extrair pose/curves via adaptador autorizado, declarar centímetros, Z-up, eixos/handedness, skeleton e retargeter. Distinguir source animation, pose após retarget e pose após IK/runtime. Verificar em fixture de projeto própria. A translação do retarget pode mudar o rótulo se mudar a medida |

## 6. Catálogo e recuperação

Derivar poses e intervalos para catalogação local. Começar com busca por evento/parte/lado via FTS5 e aliases e filtros de tempo, rig, rights e warning. Avaliar recall@k, erro por lado, onset/offset, falsa detecção e termos sem tradução.

## 7. Edição e validação comparativa

Edição assistida propõe corte por intervalo ou ajuste de retargeting em revisão separada. Preservar fontes, medir deslizamento, desvios de root, joelho, contato e paridade antes/depois. Os sinais complementam validação geométrica e não demonstram causalidade ou qualidade artística.

## 8. Transferência para Studio e Hub

Forge mantém a geração de eventos, o manifesto derivado e os adaptadores. Studio usa seu workspace e execução supervisionada para orquestrar a comparação em Unreal ou Godot e conferir o mesmo clipe e perfil. Agent Hub seleciona eventos e alertas vinculados ao hash, com expansão para medidas e quadros autorizados. A trilha offline registra tokens como `not_reported`.

## 9. Evidências da prova

A [prova própria](../../cross-project/forge-engine/experiments/motion-signals/README.md#bvh-glb-fbx-e-índice) compara 120 frames de BVH, GLB e FBX em Blender 4.3.2 Linux. A reimportação FBX padrão colocou todos os eventos **um quadro depois**. Com `anim_offset=0.0` a reimportação recuperou as janelas do BVH e coincidiu a seis casas nos pontos amostrados, igual ao GLB da mesma cadeia Blender. A sonda detectou a lateralidade correta, separou o alerta físico do deslocamento de raiz, respondeu 5/5 consultas incluindo uma negativa e produziu uma proposta de corte. 20.290 B → 211 B numa consulta, com perda intencional de granularidade e alerta preservado. O recibo contém tempos medidos. Prova de utilidade localizada, sem reprodução do código acadêmico, retargeting de produção, benchmark de tokens ou homologação dos importadores do Forge.

## 10. Critério de promoção

Próximo gate após o trabalho atual do Forge: clipes próprios com 2+ rigs, mão direita/esquerda, contato e ação sem evento, refs aprovadas, falso positivo e tempo em ms/frames com margem declarada. Executar GLB/BVH/FBX nos adaptadores existentes, e VRMA/Unreal nos consumidores. Só então ligar o resultado ao catálogo. [Matriz e aceite](../../audits/TRANSFER-PACKAGE-2026-12-11.md#6-complemento-motionscript)
