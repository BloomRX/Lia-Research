# Bancada posterior · Codex, SVG & 3D Design e Blender

[Handoff Lia Avatar](../../HANDOFF.md) · [Fontes e limites da investigação P0](../../../../repositories/openai-svg-3d-design/REPORT.md)

| Campo | Valor |
|---|---|
| Estado | PROPOSTO · execução pendente |
| Autorização | Decisão dos responsáveis após os gates C2/C3 |
| Alvo | Windows x64, Ryzen 5 5500, 16 GB RAM, RX 580 8 GB 2048SP |
| Custos | Capacidades já incluídas da conta autorizada. Sem compra de créditos, APIs pagas, CUDA, ROCm, TRELLIS ou Tripo |
| Saída | Arte, clipes e recibos em bancada. Promoção exige decisão própria |

## Preparação e fixtures

Separar workspaces, caches e perfis Codex autorizados com e sem plugin fora das árvores dos produtos. Fixar versão do cliente, modelo, esforço, acesso a ferramentas, arte, eixos, unidade, rest pose, câmera, Blender, GPU/driver e sementes quando disponíveis. Fazer inventário do plugin pelo canal oficial e guardar o hash dos arquivos de configuração e manifesto permitidos. Se o pacote continuar indisponível, registrar o braço correspondente como impedido e completar os controles locais. Na bancada, Blender carrega configurações de fábrica, com autorun desabilitado, scripts revisados e saída de erro observada. [Blender CLI](https://github.com/blender/blender/blob/v4.3.2/source/creator/creator_args.cc)

| Fixture própria | Produção e controle |
|---|---|
| M1 · modelo simples | Humanoide e quatro vistas de mesma pose, escala e câmera. Comparar com referência conhecida. Exigir arquivo Blender editável, script reaplicável, GLB autocontido, rig ponderado, VRM 1.0 e morphs mínimos |
| M2 · assimetria | Personagem com manga volumosa, cabelo e adereço unilateral. Reservar ângulos oblíquos para revisão e estressar cotovelo, ombro e joelho. Avaliar UV, escala, clipping e lado de acessórios |
| A1 · reconstrução controlada | Oito poses de rig próprio conhecido com tempo, root, esqueleto 3D e contatos de referência. Projeções calibradas em duas vistas. Controles negativos com uma câmera removida, um pé oculto e uma chave espelhada |
| A2 · dança | 32 poses-chave ilustradas próprias, giro, agachamento e passo cruzado. Retarget para dois rigs com proporções diferentes, reservando poses intermediárias para revisão. Comparar interpolação simples, IK com contato e correções finais antes de VRMA |
| S1 · SVG/2D | Ícone e parte própria do mesmo personagem, PNG com alfa conhecido. Conferir contornos, aparência rasterizada e editabilidade com e sem plugin |

## Matriz pareada

| Braço | Ensaio |
|---|---|
| D0 · controle determinístico | Blender headless, desenhos próprios, joints anotados, retarget Forge e validadores. Dá a referência local de tempo, qualidade, RAM e VRAM |
| CP0 / CP1 · sem/com plugin | Mesmo GPT-6.2 Astra médio quando oferecido, prompt e entradas. Três pares por M1/A1, ordem alternada, sessão nova e até duas correções com o mesmo teto. S1 cobre o fluxo SVG |
| E0 / E1 · modelo e esforço | Comparar GPT-6.3 Astra médio no mesmo recorte. Escolher depois alto para falhas recorrentes. Medir GPT-6.2 Sol baixo/médio em tarefas mecânicas separadas, com scripts e QA equivalentes |
| R · Max | Uma escalada delimitada por falha crítica de anatomia, pele ou retarget persistente. Congelar o mesmo insumo, defeito, orçamento e rubricagem. Relatar o delta separadamente da matriz pareada |
| X · referência gerada | Braço opcional com recursos já incluídos e direitos da entrada registrados. A geração fica fora da matriz principal. Nenhum braço depende de injeção de API paga |
| Q · generalização | Repetir braços elegíveis em M2/A2. CPU primeiro. DirectML opcional, com dispositivo, operadores em fallback e comparação de precisão demonstrados |

## Aceite e medidas

| Métrica | Instrumentação e gate proposto |
|---|---|
| Modelo | Renders fixos em 8 azimutes e 3 elevações, wireframe, alfa e teste de UV/materiais. IoU mediana inicial ≥0,85 para M1. Rubrica cega de identidade, silhueta e editabilidade com 1–5 pontos e aceite inicial ≥4/5. M2 exige inspeção das partes ocluídas. Zero erro estrutural bloqueante |
| Rig e expressões | Conferir pose T, joints requeridas, bind matrices, pesos normalizados em 1e-4, morphs e deformação em poses extremas. Checar materiais, mapa humanoide, escala e expressões no VRM reaberto |
| Pose e continuidade | PCK@0,05 de altura 2D e erro médio 3D normalizado pela estatura em A1. Alvos iniciais 90% PCK e erro ≤3% para juntas visíveis. Em A2 registrar erros nos frames intermediários retidos, continuidade dos quaternions e da raiz, aceleração e jerk |
| Apoio | Janelas de apoio anotadas antes do teste. Medir deriva tangencial do pé em mundo, penetração e frames no solo. Critérios iniciais p95 ≤2 cm de deriva e ≤1 cm de penetração para a fixture de 1,7 m. Avaliar antecipação e perda de contato. Equilíbrio e inércia visual são julgados em separado |
| Interoperabilidade | Dois consumidores com capacidades conferidas. Comparar pose neutra, duração, frame final, eixos, mapa humanoide, materiais, expressão e movimento observado. Duração dentro de um frame. Registrar canais ausentes, incluindo look-at e expressão animada no exportador atual |
| Tempo e tokens | Medir tempo de espera Codex, trabalho Blender, revisor, correções e tempo total. Guardar entrada, cache, saída, raciocínio quando exposto e número de tentativas. Não duplicar cache ou raciocínio incluído no total. Campos ausentes recebem `not_reported`. Guardar custo por asset aprovado e por falha |
| RAM, VRAM e repouso | RAM de processo e sistema, VRAM dedicada, uploads, primeiro frame, estabilidade/oclusão e p50/p95/p99 de frame time. Registrar adaptador, resolução e driver reais, 3 repetições de 120 s após aquecimento e 15 min para retenção. Alvos iniciais de frame p95 ≤16,67 ms a 60 Hz ou ≤33,33 ms a 30 Hz |

Revisores recebem outputs sem braço/modelo, com critérios e vistas fixas. Anotar defeitos por ângulo e movimento, usar segundo revisor para amostra de desacordos e contar tentativas reprovadas. A matriz divulga mediana, dispersão, valores brutos e delta pareado. Calibrar limiares no D0 antes de abrir o conjunto retido. A meta RX 580 é um baseline da Lia, e a distribuição do SDK requer hipóteses de plataforma próprias. [Codex não interativo](https://learn.chatgpt.com/docs/non-interactive-mode) · [VRM e VRMA](https://github.com/vrm-c/vrm-specification)

## Extensão F01 · autoria direta e regressão por região

Continuar com M1/M2 e preservar o controle D0 e os braços CP0/CP1. Para modelos, cruzar as quatro modalidades da F01 — C++ direto, Forge nativo, Blender e Blender com SVG & 3D Design — com o mesmo briefing e rubrica. Usar o mesmo modelo/esforço nos braços comparáveis e medir diferenças de ferramenta separadamente. Ausência de plugin ou exportador no ambiente é impedimento registrado. Só usar cópias versionadas das fichas oficiais da Lia após o controle com fixtures próprias e autorização para o perfil de execução. [Tsui v0.10](../../../../repositories/openai-svg-3d-design/REPORT.md#11-atualização-p0--autoria-direta-em-c-de-hajime-tsui-v010)

| Gate | Procedimento e evidência |
|---|---|
| Entradas e câmera | Registrar hashes do rosto em alta resolução e das quatro vistas, pose, unidade, frontal, eixos e referências retidas. Acrescentar às vistas fixas as combinações yaw/pitch `0°/35°` e `±45°/35°`, `±30°/45°`, `±45°/45°`, `±60°/35°` e `±60°/45°`. Pitch positivo significa câmera elevada. Fixar centro, distância, projeção/FOV, renderer/versão, resolução, iluminação/exposição, espaço de cor, ponto da timeline, expressão e estado físico. Guardar frames neutros, poses extremas e órbita contínua |
| Comparação determinística | Reabrir o GLB a partir do SHA-256 da entrega. Produzir sobreposição de landmarks, IoU por silhueta e diferenças de imagem por máscaras de região. Normalizar erro facial pela distância interocular da referência frontal e registrar visibilidade. Em ângulos sem referência, comparar com baseline aprovado na mesma câmera e exigir avaliação visual. Fixar tolerâncias com repetição do D0 e reportar o pior delta nas regiões protegidas |
| Identidade e revisão | Entregar os renders sem autoavaliação nem identificação da ferramenta. Registrar S/A/B/C por rosto/olhos, volume em ângulos altos, perfil, cabelo, corpo/roupas e expressões, com imagem e defeito. S indica sem melhoria relevante visível na amostra; A indica ajuste pequeno; B indica defeito evidente; C indica defeito estrutural. Arbitrar divergências que afetem o aceite. A evidência numérica localiza alterações. A aprovação de identidade exige julgamento visual |
| Versão e recuperação | Guardar versão completa anterior, delta e motivo. Comparar sob as mesmas condições e incluir máscaras adjacentes, costuras e poses. Reaproveitar a revisão de uma região apenas com topologia, índices, UV, morphs, binds e pesos compatíveis. Renderizar e revisar a versão combinada. Reverter ao último candidato aprovado quando o gate de regressão falhar |
| Rebuild e GLB | Guardar fonte editável, pinos e comando de rebuild. Validar glTF, pesos, escala, normais, UV, materiais e dependências externas. Reabrir o arquivo exportado em consumidor existente com recursos conferidos. Repetir verificações estruturais e visuais após rebuild; guardar os dois hashes e a explicação para eventuais diferenças |
| Promoção a VRM 1.0 | Pelo fluxo humanoide existente, conferir metadados/direitos, mapa humanoide, pose de repouso, pesos, morphs para visemas e piscadas, MToon, transparência e escala. Verificar em dois consumidores. SpringBone, colisores, tracking e medição de frames no alvo Windows/RX 580 são provas próprias, com recibos distintos. Registrar suporte ausente ou configuração desligada |

Antes de admitir cada job, o orquestrador existente registra tetos de tempo de parede, chamadas/tokens quando observáveis, RAM, VRAM, CPU e disco, perfil e autorização local. Preservar a política `heavy.lock`. Para o piloto, usar um baseline e até duas rodadas de correção com o mesmo teto por tentativa. Parar ao atingir os gates, ao esgotar o limite ou quando a melhor correção não superar a variação medida no controle e a revisão cega não mostrar ganho material. Escalada Max continua no braço R e exige nova admissão.

Salvar checkpoints após análise, exportação, reprovação, aceite e antes de interromper por teto. Cada checkpoint lista manifesto e hashes, estado editável recuperável, baseline aprovado, alterações tentadas, último gate, consumo disponível e próximo passo autorizado. Retomar a partir do último candidato recuperável e repetir os gates afetados.

## Recibo e promoção

Registrar por tentativa IDs de rodada, fixture e braço, hashes das entradas e saídas, licença de arte e ferramentas, versão de plugin ou ausência, modelo/esforço, configuração, timestamps, revisões, custo, métricas com unidades, avisos, limitações, falhas e resultado. Preservar artefato editável e relatório de reimportação. A decisão de liberar pacote, licença de distribuição, dependência externa, cliente, política de Studio ou uso em produção é posterior ao experimento.
