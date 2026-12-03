# Registro científico para consolidação · cobertura em projeção e alfa

**Estado:** experimento isolado em Linux x86_64. Código e imagens sintéticos autorais. Sem GPUs, imagens ou dados privados dos produtos. Este resultado acrescenta um controle de oclusão e outro de composição com alfa aos testes anteriores de lateralidade, restauração por máscara e spritesheets.

| Questão | Resultado |
|---|---|
| A cobertura do atlas mede informação observada? | A média das seis vistas preenchia 12.000 texels. A filtragem por face, oclusão e amostra válida só sustentava 6.910. Na vista inferior reservada havia 541 de 1.169 pixels sem observação. |
| Qual a melhora em áreas comparáveis? | Na vista diagonal reservada, MAE RGB em 0–255 de 15,2544 na média direta, 7,0475 após visibilidade e 5,7356 após ponderação angular/confiança. Na vista inferior, incluir as lacunas como RGB zero dá 66,03 para ponderação e 19,78 para média. Isso distingue comparável, ausente e inventado. |
| Há isolamento da edição? | Uma camada sintética de 32 texels foi aplicada em separado. Os demais 11.968 texels conservaram valores exatos. |
| Pode reduzir sprite sem escurecer o contorno? | Nas 48 bordas parciais, em dois fundos, erro composto 27,9799–28,2486 com média RGBA direta e 0,1925–0,2131 com integração em cor pré-multiplicada. Godot 4.7.2 headless decodificou os PNGs com os hashes RGBA8 esperados. |

**Reprodução.** CPython 3.12.16. Rode desta pasta (`cross-project/forge-engine/experiments/views/`; no pacote era `provas/vistas/`):
`python3 -B prova.py --out saida`, com `saida` vazio. Compare métricas e hashes com [resultados/result.json](resultados/result.json). Para consumidor independente, execute `godot --headless --path godot --script res://verificar.gd -- /CAMINHO/saida/sprite-edge-premultiplied.png` e repita para o outro PNG de borda. Confira `alpha.decoded_rgba8_sha256`. A prova registra a decodificação, sem executar o importador de texturas do editor ou o renderer. Estética, Windows e desempenho GPU seguem pendentes.

**Reutilização candidata.** Conservar no documento raster o vínculo à revisão UV, as câmeras, a máscara observada e qualquer preenchimento como camadas separadas. Validar a imagem composta em duas vistas reservadas. Usar a rota de export de spritesheets existente e confrontar pixels de borda e direção no consumidor. A fixture usa calibração e confiança conhecidas, amostragem vizinha mais próxima e cor linear simulada. Interpolação, densidade, costuras, mips, canais PBR, pose e oclusões no avatar real pedem testes adicionais.
