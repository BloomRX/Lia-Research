# Inspetor de modelos do Lia Forge · recuperação e QA

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-049` |
| Data | 2026-11-29 |
| Estado | PARTIALLY_TESTED |
| Execução | Regressão da fixture sintética reproduziu limitações. Bake nativo de shape key passou em escopo mínimo. |
| Recomendação | ADAPT · recuperar o conceito e corrigir as métricas dentro do QA existente |
| Decisão de adoção | — nenhuma registrada |

## 1. Evidência histórica

O script histórico inventaria objetos, materiais, shape keys, ossos, nomes de UV, tipo de modificador e configuração do render. O código tem saída JSON, modo CLI e apresentação no editor de texto, com efeitos distintos. Foram lidos os cinco relatórios preservados, limitando esta consolidação a agregados. A coluna Armaturas vem de objetos catalogados por tipo. O campo global armaduras veio vazio nos cinco relatórios, inclusive quando existiam armaduras.

| Relatório histórico | Malhas | Armaturas por objeto | Materiais | Uso permitido na pesquisa |
|---|---:|---:|---:|---|
| Aplaybox/Hsin | 133 | 2 | 59 | Métodos de rig de controle separado, materiais por região, outlines e sombra facial. |
| Referência de artista a1 | 151 | 1 | 44 | Estrutura de cena e comparação de materiais/rig. Origem e direitos do arquivo não comprovados. |
| Invisigal | 52 | 1 | 53 | Técnicas de overlays e expressão associadas a uma malha com rig de terceiros. |
| Base modular feminina | 135 | 1 | 2 | Nomes de rig, separação de partes e custo aparente. Titularidade/licença não registrada no índice local. |
| SquishBulge/GeoNodes | 9 | 1 | 4 | Estrutura de deformação secundária e técnica para comparação própria. |

Trechos de shader, LUT, SDF, texturas, presets, meshes, rig de terceiro e assets resultados não passam a ser distribuição autorizada por constarem num relatório. Nomes, métricas e versões dos JSONs descrevem observações históricas, com limitações de truncamento e escopo. Totais antigos sob o rótulo tris são contagens de polígonos do script, portanto não entram em decisão de limite de triângulos.

[Script fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/tools/model_probe.py) · [Receitas](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/docs/ANIME_RECIPES.md) · [Licenças e classes de materiais](../licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 1-bis. O que a revisão desta consolidação conferiu no arquivo

Os agregados acima foram recontados no JSON de cada relatório, lido por `contents` + base64 na árvore fixada — sem
executar nada e sem baixar pacote. Todos os **três números das cinco linhas batem 1 a 1** com o JSON, e a anomalia do
resumo também: `armaduras` está vazio (`[]`) em 5 de 5. Medido (malhas · armaduras na lista de objetos · materiais ·
`armaduras` global): Aplaybox/Hsin 133 · 2 · 59 · `[]`; referência de artista a1 151 · 1 · 44 · `[]`; Invisigal
52 · 1 · 53 · `[]`; base modular feminina 135 · 1 · 2 · `[]`; SquishBulge/GeoNodes 9 · 1 · 4 · `[]`. Duas
informações que a tabela não traziam ficam registradas aqui: todos os cinco foram produzidos por
**Blender 5.2.2 LTS** (campo `blender`) e o `drivers = 0` da base modular é o valor do arquivo, não omissão da
leitura. As cinco chaves por objeto usadas na contagem (`tipo`) vêm da lista `objetos` de cada JSON; `materiais`,
`shape_keys_global` e `armaduras` são listas de nível superior. Isso confirma o diagnóstico de §2: o resumo global e a
lista de objetos divergem no MESMO arquivo, em 5 de 5 — é comportamento do script, não ruído de coleta.

## 2. Regressão independente

Blender 4.3.2 em Linux, projeto original sintético, autoexec desligado. O script executado corresponde ao blob cee3ca3e1d2aebc0983b719539e1201cfd10f868 do commit 9e4bc91f7115abb5137682e5814c170dd2f670ba. O oráculo usa uma malha de quatro vértices, um quad, triangulação avaliada, uma armadura ligada por modificador sem parent, apenas três vértices com peso, três owners de drivers, uma imagem em grupo aninhado e um objeto fora da cena ativa.

| Caso | Esperado | Histórico observado | Prioridade |
|---|---|---|---|
| Orçamento de triângulos | 2 triângulos para 1 quad | 1, com rótulo tris | Corrigir antes de usar para gate de geometria |
| Resumo de armaduras | 1 | 0 no resumo e 1 na lista | Corrigir e testar consistência estrutural |
| Skin | Vínculo via Armature Modifier e 3/4 vértices com peso | Sem grupos reportados sem parent | Corrigir e acrescentar cobertura |
| Drivers | Cena, objeto e shape key têm um cada | Apenas 1 reportado | Corrigir por owner e escopo de avaliação |
| Grupos de materiais | Uma imagem no grupo aninhado | 0 imagens reportadas | Evoluir travessia de grupos e assets externos |
| Escopo | Somente cena ativa quando é pedido esse modo | Incluiu objeto de outra cena | Corrigir escopo e diferenciar base, avaliada e exportada |

A revisão estática também identificou limites fixos nas listas, sem representar truncamento no resultado, e coleta por nome sem filtro de publicação. Render, porcentagem de resolução e fps/fps_base precisam de campos independentes. Falha de leitura não deve deslizar silenciosamente para zero ou sucesso.

**Fallback nativo de shape keys.** Em ensaio separado uma malha com Displace de 0,125 m preservou a topologia, o alvo relativo e o ponto médio, com erro máximo de 5,96 × 10⁻⁹ m. O controle com mudança de conectividade foi rejeitado. O teste não abrange drivers, constraints, shape keys combinadas ou outros modificadores. É uma alternativa mensurável de um caso, não homologação equivalente ao SKkeeper.

[Oráculo do probe](../../data/testing/r06-3d-create/model-probe-result.json) · [Fixture do probe](../../data/testing/r06-3d-create/model_probe_fixture.py) · [Fixture de bake](../../data/testing/r06-3d-create/native_shape_key_probe.py).

## 3. Requisitos candidatos do QA

| Capacidade | Recuperar, corrigir ou evoluir | Gate do piloto |
|---|---|---|
| Topologia e custos | Preservar contagem leve. Separar vértices, polígonos e loop triangles, base/avaliado/exportado, LOD, instâncias e primitivas. | Rodar quad, n-gon, modificador, instância e outra cena. Confirmar triângulos no glTF exportado. |
| Rig e skin | Corrigir vínculo por modifier/armature, bones deform/control e unidades/eixos. Medir vértices sem peso, soma de pesos, influência, bind e máximos. | Negativos com parent ausente, joint inexistente, uma lacuna de pesos e alterações de root. Usar comparação de deformação R06. |
| UV e material | Registrar presença de UV, cobertura, overlap esperado, imagem ausente, caminhos removidos na saída pública, materiais compartilhados e grupos recursivos com guardas. | Perda de textura ou inversão de lado falha mesmo quando cobertura UV é integral. Comparar atlas pós-projeção. |
| Shape keys, drivers e clipes | Separar keys relativas, owners de driver, Actions, NLA, timebase, pose, camada e previsões vs. resultados avaliados. | Contar drivers e dependências sem executar scripts arbitrários. Preservar as curvas e reavaliar múltiplas poses em fixture. |
| Saídas e validação | Duas camadas, relatório de cena e resultado por consumidor. Reusar importadores/validadores de GLB, FBX e VRM/VRMA da R06. | Identificar clipe, hierarquia, root, consumidor do formato e conservação de pesos. Um arquivo legível sem clipe não é aprovação de animação. |
| Publicação | Schema versionado, modelo de proveniência existente, agregados sanitizados e códigos de alerta. Separar detalhe local de sumário compartilhável. | Falha por link, path, dado de origem, segredo, nome sensível ou payload restrito. Nenhum original de terceiro em evidência. |
| Avaliação artística | Manter checklist humano por parte, vista e pose após gates técnicos. | Identidade, leitura de silhueta, estilo, fidelidade às referências e aparência em movimento só recebem aceite humano. |

O QA se apresenta na inspeção, comparação de versões e resultado do workflow existentes. Candidatos ainda precisam de contrato do produto, autorização de desenvolvimento, teste no Windows e regressões sobre outras versões do Blender. O piloto futuro deve preservar falhas no histórico, um diff semântico legível e origem da ferramenta.

## 4. Protocolo reproduzível

Use uma pasta descartável que só contenha a fixture. Obtenha o script pelo permalink acima e confira seu Git blob. De dentro da pasta de testes, rode os comandos com Blender na versão desejada e autoexec desabilitado. O comparador usa somente os arquivos sintéticos gerados.

```text
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python model_probe_fixture.py -- LAB
blender --background --disable-autoexec LAB/fixture.blend --python-exit-code 1 --python MODEL_PROBE_PINADO.py -- --out LAB/raw-probe.json
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python native_shape_key_probe.py
```

LAB é um diretório existente e gravável. Os resultados esperados estão no JSON do oráculo. Para integrar ao Forge, rode o validador no consumer com a mesma fixture, depois em perfil Windows com as versões-alvo e assets autorizados.
