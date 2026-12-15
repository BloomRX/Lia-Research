# Produção da Lia 2D · protocolo e handoff LR-FORGE-065

A [auditoria](REPORT.md) e o [ensaio reproduzível](bench/README.md) documentam os caminhos A/B/C. A autoria fica no Forge. A avaliação e a reprodução pertencem ao SDK Avatar modular. Studio agenda as etapas e guarda os recibos. A primeira entrega candidata usa o formato nativo Lia.

## 1. Entrada e cinco fichas

1. **Congelar o lote.** Ler localmente as fichas aprovadas, sem escrita nos originais. Registrar revisão, origem, SHA-256 por arquivo, permissões e pasta de trabalho. Distinguir a ficha oficial da imagem frontal derivada da bancada anterior. Se não houver autorização para envio, usar arte local e revisão manual. [Estado das fichas](lia-delta.md)
2. **Pose neutra.** Verificar corpo inteiro, pés, cabeça, margem, olhos abertos, mãos livres e lado de cada acessório. Se apropriado, usar cópia da vista autorizada como A-pose. Para pose incompleta, sentada ou lateral, manter a arte original e autorar um derivado adequado, com layout e identidade aprovados. Registrar a relação entre as duas referências.
3. **Cinco folhas.** `angles` 3×3 horizontal/vertical com expressão neutra e `expressions` 3×3 com o mesmo enquadramento e nove estados. `wave`, `emphasize` (apontar) e `excited` (paz) 3×2, com mesma mão e transições entre repouso e pico. Registrar célula, decisão, lado, juntas e arte aplicada. Confirmar dedos, manga, acessórios, silhueta, cor e identidade. Fichas existentes podem fornecer parte dos elementos. Auditar o que faltar em vez de reconstituir o conjunto todo.
4. **Origem externa opcional.** Codex integrado exige disponibilidade, autorização de envio, direitos e cota. PNGs do usuário, inclusive via Flow, entram pelo mesmo manifesto local com fonte e direitos. Aceitar equivalentes preexistentes. Regenerar só áreas/células rejeitadas. A preparação manual continua um caminho sem API. [Folhas no upstream](https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/references/five-sheets.md) · [Licenças](licencas.md)

## 2. Autoria e preservação

- **Forge C2/C3 e T11.** Etapa raster recebe PSD/PNG autorizados, recortes e máscara binária. Cada parte tem ID estável, papel, origem, forma, ordem, partes oclusas e estado. Separar material visível de underpaint em olho, boca, pescoço, cabelo, manga, palma, dedos e acessórios. Manter undo e aprovação por região. Aplicar patch somente à parte e versão indicadas. Exigir igualdade de RGBA fora da máscara.
- **Forge rig2d.** Registrar landmarks do rosto, íris/pupila, tampas da boca, cabelo raiz/ponta, ombro–cotovelo–punho–dedos, barra e junções da roupa. Guardar medidas e controle no mesmo canvas, com pivôs/assimetrias definidos. Entregar atlas, malha/warp, UV e máscaras com IDs que sobrevivam ao rebuild. O compositor de recortes atende ao teste inicial. Rodar o ensaio paramétrico no candidato Avatar 2D.
- **Avatar Core/2D.** IDs semânticos para blink, gaze, sorriso, amplitude/visemas, yaw/pitch/roll, física e gesto. Cada binding tem range, neutro, modo de mistura, autoridade e reset. Evitar dupla escrita entre clips e física. Perda de tracking estabiliza em estado previsto e mantém instâncias isoladas. Provar rosto misturando blink + fala + expressão, condição que deve permanecer válida após nova roupa.
- **Studio.** Registrar versão da receita, insumo, partes, guia, parâmetros, SHA do pacote/preview, consumidor e decisão visual. Etapas avançam por evidência. Uma revisão deve reabrir o mesmo candidato que obteve o recibo numérico. Contratos anteriores permitem revisão focal sem regerar fontes. [Estado Lia](lia-delta.md) · [Código upstream](rig.md)

## 3. Aceites a verificar no candidato

| Etapa | Medida e negativo controlado | Componente |
|---|---|---|
| Fonte e folhas | Grade/células e correspondência de lado, fonte por hash, landmarks e origem autorizada. Rejeitar folha duplicada, mão fora do quadro, identidade trocada ou PNG estruturalmente válido com grade errada. | Forge e revisor de arte |
| Partes e patch | Máscara binária, peça/versão validada, 0 alterações fora da região permitida. Cobrir material revelado no movimento. Injetar buraco de cobertura, alteração fora da máscara e ordem indevida. | Raster e Workflow Engine Forge |
| Face AV3b | Neutro→extremo→neutro nos nove ângulos. Canto dos olhos, oclusão íris/pálpebra, boca/fala independente e winding de triângulos. Detectar têmpora sem cobertura em ≥2 frames, drift do pivô ou expressão apagando blink. | Avatar 2D e revisão Forge |
| AV4 roupa/cabelo | Raiz fixa, ponta em envelope aprovado, tempo de convergência, efeitos live/bake, reset, perda de captura e isolamento. Inspecionar 30/60/120 Hz e delta de tempo irregular. | Avatar Core/2D, fixtures de runtime e revisão visual |
| Mãos e braços | Residual de ponta normalizado pelo comprimento do braço, lateralidade, contato de punho/manga, frames de subida/pico/retorno. Provar alvo inalcançável, pico de um frame e troca de desenho sem variante intermediária. | Rig2D e avaliação Avatar |
| Entrega | SHA do exato build, atlas, PSD e pacote, render reaberto no consumidor, versões e direitos. Prova originada na árvore de desenvolvimento não atesta o pacote. | Studio, Forge e destinatário |
| Windows e recursos | Windows 11, Ryzen 5 5500, 16 GB, RX 580 8 GB. Versão do driver e binário. Medir preload e steady state com 512/960/1.536 px, tempo de build/preview, p50/p95 dos frames e pico RAM/VRAM. Repetir 3 vezes por braço comparável. | QA em hardware alvo, com isolamento de carga |

Para comparar A/B/C, use mesmas fichas, material, pivôs, alvo e critério visual quando os formatos permitirem. Caso SDK/licenças ainda bloqueiem playback B, siga A/C e registre a pendência de B. Antes de escalar, ensaie uma técnica por vez, com output/QA equivalente. [Comandos e resultados atuais](bench/README.md)

## 4. Interoperabilidade e retenção

| Contrato | Autoridade | Condição de troca |
|---|---|---|
| PSD/PNG + manifesto | Arte, camadas, IDs, geometria e máscaras autorais. | PSD é raster editável. Exigir manifesto de IDs, visibilidade, ordem e partes omitidas. Preservar pivôs/warps/curvas no documento rig, com teste de leitura. |
| Nativo Lia 2D | Forge conserva autoria, Avatar Core/2D avalia/reproduz. | Vínculos semânticos adequados aos consumidores. Prova de efeitos, timestep e formato no candidato antes de publicar. |
| MOC3/ZIP local | Saída de runtime compilada, com model3/CDI/texturas/physics3/exp3/motion3. | Porta opcional e inicialmente experimental. Manifesto da perda por campo, versionamento do adaptador, confirmação do titular para SDK e proveniência do writer. PSD não equivale a projeto Cubism Editor `.cmo3`. |
| Cubism Web ou distribuído | Pacote e consumidor específicos. | Revisar termos de Core e Framework, publicação e aplicação expansível. Viewer HTML embute o modelo e paths locais. Compartilhar capturas sanitizadas e recibos, sem assumir que o HTML pode circular. [Matriz de direitos](licencas.md) |

Reprocessamento parte de uma cópia e registra contrato anterior. Retenção reaproveita o classificador existente do Lia, em prévia por item, com hash, referências consumidoras e prova de reprodução. Preservar originais, edição, baseline e recibos de revisão. Revisar antes de remover um rascunho. Guardar entradas suficientes para reconstituir previews.

**Ordem para a coordenação.** Primeiro liberar acesso local às fichas e fechar fonte/partes/face em uma região aprovada. Depois validar AV3b/AV4 e medir na máquina alvo. A prova licenciada de Cubism vem após o gate de direitos. O [Radar R5](../../cross-project/character-creation/GEMINI-X-2026-12-15.md) referencia esta entrada e encaminha novidades de autoria 3D e animação.
