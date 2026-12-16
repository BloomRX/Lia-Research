# Adendo P0 · método de produção 3D da Lia nos pilotos 03–07

[Acompanhamento da auditoria arquitetural](../../../../audits/AUDITORIA-ARQUITETURAL-LIA-2026-12-16.md) · [Protocolo F01 existente](PROTOCOL.md) · [LR-FORGE-060 e atualização Tsui](https://github.com/BloomRX/Lia-Research/pull/24)

| Campo | Registro |
|---|---|
| Estado | Auditoria documental preliminar. Produção suspensa para refinamentos artísticos dos pilotos 03–07, conforme direção, até identificar o método. |
| Alcance | A direção avaliou o pacote AV4 separadamente. Na sessão em nuvem, faltaram as fontes e o pacote privado dos pilotos. |
| Decisão | Preservar partes 2D como base de produção e Pipa como fixture técnica. O modelo 3D atual segue sem aprovação como Lia oficial. Homologação técnica e aceite artístico final têm gates próprios. |
| Execução | Nenhuma modelagem, instalação, chamada paga ou edição de produto nesta auditoria. |

## Evidência e causa

A direção observou aparência de massinha, cabelo simplificado, olhos pouco detalhados e baixa fidelidade facial. O Forge verifica estrutura, arquivos, atributos de skin e bindings no escopo de cada slot, registra hashes e mantém o checklist visual pendente. A receita começou em **17f2e36**, teve vínculos faciais em **730efe6** e foi inspecionada em **f2fa318**. Ficha01.png e Ficha02.png são fixadas por SHA-256. Frente, perfil e costas são exigidos e o detalhe de rosto/cabelo/uniforme é opcional. As vistas são verificadas estruturalmente, e sua correspondência à malha ou à identidade depende de revisão. O estado observado ao cadastrar só as fichas foi BLOCKED_BY_EXTERNAL_INPUT. Com entradas completas, o código mantém BLOCKED_BY_APPROVAL e critérios visuais pendentes. [Slots e critérios restritos](https://github.com/BloomRX/Lia-Forge/blob/f2fa3186574ae2208e829d337edc8895f2dcb906/shared/character/canonical-definition.mjs) · [Inspetor](https://github.com/BloomRX/Lia-Forge/blob/f2fa3186574ae2208e829d337edc8895f2dcb906/shared/character/canonical.mjs) · [Evidência da candidata](https://github.com/BloomRX/Lia-Forge/blob/f2fa3186574ae2208e829d337edc8895f2dcb906/docs/RELEASE-CANDIDATE.md)

A primitiva hair-lock no Forge usa um tubo afunilado, guia Catmull–Rom opcional, UV cilíndrico com costura, 2–16 segmentos e 3–8 lados, com vínculo rígido opcional a um osso. É uma possibilidade a verificar na cadeia original. Sua presença no código não demonstra uso no penteado dos pilotos. O Robô Pêndulo Forge→Stage é controle de exportação VRM, com prova histórica em outro asset. [Código da mecha](https://github.com/BloomRX/Lia-Forge/blob/f2fa3186574ae2208e829d337edc8895f2dcb906/shared/forge-engine/mesh-recipes.mjs) · [Controle VRM](https://github.com/BloomRX/Lia-Forge/blob/4fabdaf8e74adb2973a187058e56deb27e12cd8e/docs/RIGGED-GLB-VRM.md)

O método real, o briefing, o modelo/esforço, a origem das malhas, a topologia, a triangulação, os UVs, a texturização, as iterações, o uso de franquia e a promoção individual dos pilotos ficaram **indeterminados** ou **not_reported**. Há uma lacuna verificável entre o gate técnico e o aceite visual. A hipótese de promoção de um protótipo como candidato artístico depende de ligar o briefing, o relatório de revisão e a decisão ao SHA da mesma entrega.

### Diagnóstico ao recuperar a fonte

Comparar a mesma malha em **neutro e wireframe**, **materiais de autoria sob luz fixa** e **GLB/VRM reaberto**. Fixar câmera, escala, exposição, iluminação, vistas e estado de morph.

| Sintoma relatado | Evidência discriminante |
|---|---|
| Fidelidade facial baixa | Landmarks e contornos do nariz, mandíbula, olhos e bochechas em frente, perfil e oblíquas altas. Erro em neutro aponta para volumes/seções ou topologia. Uma alteração após exportação pede conferência de eixos, normais e morphs. |
| Olhos pouco detalhados | Close e escala final com pálpebras, íris, pupila, cílios, contraste e reflexos. Isolar anatomia do mapeamento UV, alfa, material e iluminação. Comparar piscar e olhar nos ângulos retidos. |
| Cabelo simplificado | Separação de couro cabeludo, massas, franja e mechas. Comparar costas, perfil e oclusões do rosto. Conferir guias, perfis, espessura, UV, cartões, transparência e interseções. |
| Aparência de massinha | Comparar volumes e curvatura no neutro com acabamento autoral. Conferir tonalidade, rugosidade, normais, gradientes, detalhes de textura e legibilidade no consumidor. |
| Roupa, silhueta e deformação | Conferir gola, emblema, peças, espessura, costuras e dobras em repouso e pose. Comparar wireframe, triangulação, normais/tangentes, UV e pesos antes/depois do export. Registrar overlaps UV intencionais. |

## Comparadores já catalogados

| Referência | Técnica que informa a F01 | Limite |
|---|---|---|
| Tsui v0.10 | Rosto em alta resolução, quatro vistas, seções interpoladas, splines, mechas independentes, inspeção do GLB realmente exportado, yaw/pitch e preservação de versões por região. | Único GLB relatado com Astra:Max e vídeo conferido. Fonte C++, rebuild, VRM e custo efetivo continuam sem prova. Usar paráfrase e técnica autoral. [Publicação](https://x.com/hajimetwi3/status/2132837487890550820) · [PR #24](https://github.com/BloomRX/Lia-Research/pull/24) |
| Codex/Blender e SVG & 3D Design | Fonte reeditável com curvas, modificadores, UV, materiais e shape keys. Parear com/sem plugin no mesmo ambiente. | O efeito independente do plugin não foi medido. [F01](PROTOCOL.md) |
| Jurilog, Yukichi, Zero | Revisão de olhos, franja e cel shading, coerência multivista e autoria modular do personagem. | Variação simultânea de insumos, modelos, ferramentas e acabamento. [Adendo 07A](https://github.com/BloomRX/Lia-Avatar/pull/1) |
| Mankyu e PassionLip | Separar geração de base, autoria de shape keys e física secundária. Mapear o comportamento para VRM na fixture local. | Tripo + Astra/Codex está documentado para um trabalho histórico de Mankyu. O caso recente ficou sem confirmação; PassionLip é relato de clipe. PhysBone e SpringBone têm contratos diferentes. [R5](https://github.com/BloomRX/Lia-Research/pull/23) |
| Makery e Stefan | Distinguir direção visual, montagem, malha, rig e apresentação. Os pacotes Stefan permitem examinar código e efeitos em casos específicos. | Makery é fluxo de vídeo. No exemplo do tigre de Stefan, as malhas iniciais externas e o acabamento variam. [Makery](https://github.com/BloomRX/Lia-Research/pull/19) · [Stefan](https://github.com/BloomRX/Lia-Research/blob/5e635eacf69ee585c51ae1aa8dbccae5fd955fc7/repositories/stefan-3d-ai/REPORT.md) |

## Checklist de recuperação local

Manter os artefatos no ambiente privado. No Research, registrar apenas metadados autorizados, hashes e referências. Para **cada piloto 03, 04, 05, 06 e 07**, marcar cada campo como **recuperado**, **ausente**, **indisponível** ou **not_reported**. Nomes não confirmados são descritos pela função do arquivo.

| Campo | Arquivos ou registros a recuperar | Conferência de saída |
|---|---|---|
| Entrada e direitos | Ficha01.png, Ficha02.png, vistas adicionais e crop facial realmente usados. Manifesto do run e, se existente, lia-canonical-avatar/production-manifest.json. | Hashes, revisão das fichas, autorização, pose, ângulo e origem das vistas. |
| Sessão e prompt | Brief e instrução efetivamente enviados; correções por rodada; sessão/run, recibos com modelo resolvido, esforço, tempo, chamadas, tokens e franquia quando observados. | Ligar sessão ao arquivo criado; excluir credenciais e conversas fora do escopo. |
| Fonte e geração | Fonte .blend, versões intermediárias .blend/.blend1 se pertinentes; scripts Python, JavaScript ou C++; parâmetros, pinos, manifesto de dependências e comando de rebuild/export. | Identificar revisão inicial, final e versões antes/depois de remesh, triangulação ou decimação quando existirem. |
| Dados de aparência e rig | Meshes, mapas UV, texturas efetivamente referidas, materiais, câmera/luz/renderer, rig, pesos, shape keys, mapa humanoide e mapa facial. | Conferir caminhos relativos e integridade dos arquivos. Distinguir autoria, apresentação e export. |
| Derivados | GLB/VRM efetivamente avaliados, relatórios de export e, quando emitidos, manifest.json e avatar-report.json. | SHA-256, versão de fonte, recorte avaliado e consumidor que reabriu o arquivo. |
| Revisões e decisão | Prancha e vídeo por rodada, capturas do arquivo reaberto, rubrica, notas, aprovação/reprovação, justificativa de promoção e decisões sobre correções. LEIA-ME-AVALIACAO.md e manifesto do AV4 se apontarem para os pilotos. | Ligar cada revisão ao SHA da entrega e registrar o estado técnico e artístico de forma independente. |

Começar pela prancha de revisão do nariz do piloto 06 e pelas provas de franja e integração Stage do piloto 07. Os caminhos completos fornecidos pela direção ficam no handoff privado. A ligação dessas imagens à cadeia 3D ainda precisa de verificação.

**Saída mínima:** cinco linhas no formato **piloto → sessão → fonte → export → prancha → decisão**, com caminho privado e SHA-256 por artefato encontrado. Explicitar se os cinco compartilham uma base e quais regiões realmente mudaram.

## Aplicação A–D da F01

A–D é um recorte de produção oficial dentro do [protocolo F01](PROTOCOL.md). Usa seus controles, rubrica, limites, checkpoints e promoção. Preserva M1/M2, D0, CP0/CP1, E0/E1 e R. As quatro modalidades do estudo Tsui continuam relevantes como controles de técnica. A–D organiza a comparação específica da Lia.

| Braço | Delimitação e evidência |
|---|---|
| A · Método 03–07 | Comparar as cinco versões como histórico. Reproduzir uma versão representativa quando fonte, comando e ferramenta originais forem recuperados. Se forem insuficientes, classificar como baseline observacional. Uma reconstrução aproximada tem identidade própria. A rota Forge nativa permanece controle quando houver técnica equivalente. |
| B · Código direto | Aplicar seções faciais, splines, mechas independentes, olhos e roupa por partes. Preservar fonte, parâmetros, triangulação, UVs e export reaplicável. Revisar o GLB reaberto. |
| C · Blender procedural | Fonte Python e .blend, curvas, modificadores, UV, materiais e shapes por região. Usar CP0/CP1 da F01 para separar o efeito do plugin quando disponível e autorizado. |
| D · Híbrido | Entra se B ou C demonstrar vantagem concreta por etapa. Exemplo: geometria de seções/mechas por código e revisão facial/UV/shapes no Blender. Demonstrar preservação da editabilidade, regiões e dados entre etapas. |

Usar cópias autorizadas das **mesmas fichas oficiais fixadas por hash**. Se faltar uma vista de apoio, todos recebem o mesmo complemento aprovado e com proveniência. Reservar oblíquas para revisão cega. O primeiro recorte é cabeça, olhos, cabelo, gola e ombros; corpo e rig completos só avançam após o gate de identidade. Medir fidelidade, silhueta, cabelo, olhos, vestuário, topologia, triangulação, UV, materiais, deformação, expressão em repouso e em pose. Medir tempo total, retrabalho humano, tentativas, chamadas, tokens/cota quando disponíveis, RAM/VRAM e desempenho no alvo Windows Ryzen 5 5500, 16 GB, RX 580 8 GB.

Fixar modelo/esforço e orçamento nos braços prospectivos em comparação. Adotar baseline e até duas correções com teto explícito e checkpoints por região. Se a base continuar falhando no gate de identidade após a correção estrutural, preservar a prova técnica e encerrar o braço. Testar escalada de esforço só em defeito delimitado e com nova admissão. Sem nova geração enquanto origem e gate da base não estiverem registrados.
