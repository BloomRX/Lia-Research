# Planta estruturada e revisão jogável

Prova própria em dois cômodos sintéticos. A entrada usa coordenadas em metros no plano XZ e altura em Y. IDs de sala, parede, abertura e objeto são estáveis. A revisão mantém as edições autorais separadas da compilação. A exportação usa glTF 2.0 com partes nomeadas, materiais, duas câmeras e luz. A validação da planta ocorre sobre proxies de colisão e uma grade de navegação. O consumidor recebe o documento de revisão com o pacote exportado quando a finalidade exigir semântica além da malha.

## Fluxo de planta

Execute em Linux e faça a homologação separada no ambiente de destino.

```sh
python3 compile_plan.py --out /tmp/lia-plan-first
python3 compile_plan.py --out /tmp/lia-plan-second
diff -r /tmp/lia-plan-first /tmp/lia-plan-second
godot --headless --path . --script physics_probe.gd -- /tmp/lia-plan-first
blender --background --factory-startup --python blender_probe.py -- /tmp/lia-plan-first/revised.gltf
```

A parte editável é a malha composta de nós com nomes e transformações. Uma cena de consumidor ainda precisa reconstruir colisores e navegação a partir do contrato. A prova usa paredes ortogonais, salas retangulares, um único piso, volumes AABB e agente cápsula de 0,60 m de diâmetro. A grade é um oráculo limitado de conectividade e suas arestas passam por teste físico no Godot. NavMesh nativo, portas animadas, subida de escadas, percurso real comandado por personagem, iluminação final, Unreal, Unity e desempenho na RX 580 permanecem gates próprios.

A reabertura acima comprova a leitura dos `.gltf` da fixture. O [gate do produto](../../../../audits/TRANSFER-PACKAGE-2026-12-11.md#5-complemento-meng-to--autoria-de-ambientes) exige o mesmo GLB aprovado pelo Khronos glTF-Validator e reaberto no consumidor.

## Reprodução complementar

Na raiz do Lia Research, informe o checkout público fixado como `mto_checkout` e use o mesmo ambiente da validação. O gerador lê dados e código como texto. A sonda Ink carrega somente o extrator revisado, com placas sintéticas e Pillow 13.0.0. Os testes Bellwater em Node 24.24.0 usam apenas os três scripts de teste e suas funções puras.

```sh
git -C "$mto_checkout" rev-parse HEAD
python3 repositories/mengto-skills/inventory.py "$mto_checkout" /tmp/mengto-skills.tsv
cmp data/inventory/mengto-skills.tsv /tmp/mengto-skills.tsv
python3 repositories/mengto-skills/ink_probe.py "$mto_checkout"

(
  cd "$mto_checkout" || exit
  node --permission --allow-fs-read=. --test --test-isolation=none \
    agent-skills/game-development/build-game-farming/scripts/farming.test.mjs \
    agent-skills/game-development/build-game-fishing/scripts/fishing.test.mjs \
    agent-skills/game-development/build-game-cooking/scripts/cooking.test.mjs
)
```

Use o pin `7064d61dc9e1df72e561bff9f7d3d4b039b22a86`, com a árvore de skills presente. O controle de física anterior continua no [oráculo de level blocking](../../../agents/experiments/level-blocking/README.md). Para o gate G2-1, execute o [decodificador](../views/godot/verificar.gd) separadamente para cada PNG de borda, passando o caminho absoluto após `--`. Os hashes esperados estão no [recibo RGBA8](../views/resultados/godot-image.json).
