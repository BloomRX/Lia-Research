# Bancada posterior · Codex, SVG & 3D Design e Blender

[Handoff Lia Avatar](../../HANDOFF.md) · [Fontes e limites da investigação P0](../../../../repositories/openai-svg-3d-design/REPORT.md)

| Campo | Valor |
|---|---|
| Estado | PROPOSTO · execução pendente |
| Autorização | Decisão dos responsáveis após os gates C2/C3 |
| Alvo | Windows x64, Ryzen 5 5500, 16 GB RAM, RX 580 8 GB 2048SP |
| Custos | Capacidades já incluídas da conta autorizada. Sem compra de créditos, APIs pagas, CUDA, ROCm, TRELLIS ou Tripo |
| Saída | Arte, clipes e recibos em bancada. Promoção exige decisão própria |

## Aplicação à produção oficial da Lia

O [adendo P0 dos pilotos 03–07](AUDITORIA-PILOTOS-03-07.md#aplicação-ad-da-f01) vincula A (baseline histórico), B (código direto), C (Blender procedural, com CP0/CP1 quando disponíveis) e D (híbrido condicionado) a esta F01. Recuperar a cadeia original e passar o gate de identidade no recorte facial antes de refinar os pilotos ou escalar ao corpo inteiro. Aplicam-se os controles, recibos e requisitos de promoção abaixo. O [delta Tsui v0.10](https://github.com/BloomRX/Lia-Research/pull/24) é complementar.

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

## Recibo e promoção

Registrar por tentativa IDs de rodada, fixture e braço, hashes das entradas e saídas, licença de arte e ferramentas, versão de plugin ou ausência, modelo/esforço, configuração, timestamps, revisões, custo, métricas com unidades, avisos, limitações, falhas e resultado. Preservar artefato editável e relatório de reimportação. A decisão de liberar pacote, licença de distribuição, dependência externa, cliente, política de Studio ou uso em produção é posterior ao experimento.
