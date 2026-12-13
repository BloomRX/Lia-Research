# Recebimento e verificações · Stefan 3D AI

[Relatório por projeto](REPORT.md) · [Inventário de variantes](INVENTARIO.tsv) · [Todos os membros](MEMBROS.tsv) · [Post do autor](https://www.patreon.com/Stefan3DAI/posts/openai-created-6-178016139)

## Identidade do pacote

| Campo | Valor observado |
|---|---|
| Publicação | Patreon ID 178016139, 12/12/2026 |
| Objeto | GPT 6.3 Astra Tests.zip, 4.602.616.466 B recebíveis |
| HTTP | 138 intervalos 206 do mesmo objeto, ETag multipart 795c88aab57601cc4e701ae1e3d5b180-69 |
| SHA-256 integral | `8d51a2af271b5a7d512f7aae217a0f685f1a257eee67e1b9ae576abcf50fc19e` |
| Diretório central | Offset ZIP64 4.602.353.813, 262.555 B de diretório central, 2.119 entradas |
| Janela final usada para identificar diretório e trailers | Bytes 4.602.353.813–4.602.616.465, SHA‑256 540f676af36f773dd4368633a22d6cbb009600ba317a752482c58312c34bf72e |
| Seleção | 976 membros, 919 lidos integralmente com tamanho e CRC conferidos, 57 prefixos. A verificação integral posterior cobriu os 2.119 membros |
| Ambiente | Linux x86_64, Node 24.22.3, Python 3.12, zlib e libzstd. Sem instalação ou execução de players. |

O SHA-256 de diretório central ancora a janela final. O SHA-256 integral foi calculado em separado, sobre os 4.602.616.466 bytes. O ETag é identificador oferecido pelo servidor, sem interpretação como checksum criptográfico integral. Para reproduzir, obter pelo URL oficial o mesmo ETag e offset final. Usar ZIP64, recusar caminhos ascendentes, links, criptografia e identificadores repetidos. Conferir CRC32 e tamanho descomprimido de cada membro utilizado. As 24 variantes e os dois grupos históricos somam 2.038 membros no [inventário de variantes](INVENTARIO.tsv). Os outros 81 são 64 inputs, oito briefs, oito páginas de comparação e um índice. A [lista integral](MEMBROS.tsv) contém todos os caminhos, CRC-32, tamanhos e hashes calculados. [ZIP oficial](https://pub-3cefa567f3264f86a869f765c25e4524.r2.dev/GPT%206.3%20Astra%20Tests.zip)

## Metadados e testes locais

| Verificação | Como repetir | Resultado |
|---|---|---|
| GLB | Ler magic, versão, comprimento e bloco JSON. Contar joints das skins, UV dos primitives, materiais, imagens, clipes e extensões. Triângulos via accessors em modo TRIANGLES | 37 GLBs lidos com cabeçalho e chunks conferidos. [JSON estrutural](INTEGRIDADE.json) distingue UV0, skinning, morphs e extensões. Validação Khronos integral e inspeção da geometria de deformação seguem pendentes |
| Identidade T07 Astra | Decodificar blocos base64 GLB do HTML e comparar tamanho/CRC a T01 e inputs. Calcular SHA-256 do tigre original e do bloco embutido | Oito GLBs embutidos com coincidência de tamanho/CRC. A leitura completa posterior confirma que o original T01 e a cópia embutida têm ambos 16.189.076 B e SHA-256 7fb2ef85bbbbaaef9c87a8efabea8bb209fabcc14cc6f52c77306f3100840e1d |
| Blender e Windows | Ler a primeira frame Zstandard de cada .blend. Para os players, ler MZ, e_lfanew, assinatura PE e campo Machine | 14 primeiros blocos identificados como BLENDER · v0501. Os três players Unity principais são PE x86-64 (0x8664) |
| Sintaxe Python | Rodar ast.parse sobre bytes dos .py amostrados, sem import, callbacks ou bootstrap | 285 fontes aceitas na sintaxe do parser local. Imports externos e API bpy ficam por validar |
| CSV de rigidez T02 | Recalcular pico por coluna e número de frames com colisões declaradas. Usar os nomes de coluna por variante | Astra/Fable 480 frames, 0 pares declarados, picos 0,000284963 mm e 0,00014 mm com técnicas diferentes. Não recalcula contato a partir da malha |
| Ledger T04 | Em Astra e Neon, somar volumes em banco de baldes, correias, calhas, jato/voo e pilha. Em Fable, somar material equivalente solto e derramamento. Comparar com corte, e com subconjunto de esteiras e pilha separado | Residual máximo ~1,0E−9 / 0,0020 / 0,0046 m³ para Astra/Fable/Neon sob suas unidades e arredondamentos. Estoque parcial pode divergir mesmo quando o total fecha |
| Titanic | Avaliar só lines.mjs do Astra, hull.js Fable e shipSpec.js Neon em vm.SourceTextModule. Testar contagens, intervalos de meia-boca e ida e volta de eixos | 15 anteparas e 10 conveses em cada. Largura nominal ~28,19 m. Neon preserva [9, 2, −3] na ida e volta. Não executa visualizador |
| Crash Derby | Executar por allowlist sim.js/rules.js/drive.js/damage.js (Astra) e sim.js/cars.js (Fable), sem process, rede, DOM, import dinâmico, geração de código ou acesso a disco dentro da VM. Rodar TestRun(index 0–3) até contato. Fable usa createWorld(mode=crashtest, seed=1) até concluir. Bots com Derby(884) e createWorld(seed=1, autoplay=true) | Amassamento crescente nos três impactos centrais; diferença esquerda/direita no offset >0,10 m. Partidas encerradas, com 106 e 137 eventos. Números e tempos de simulação no relatório |
| Frame time | Calcular 1.000×n/soma dos intervalos, percentis por nearest rank e máximo dos CSVs Astra | T01 5.494 amostras, média 152,62 fps, p95 7,2 ms, p99 7,6 ms, máximo 32,2 ms. T07 desktop p95/p99 5,6/5,7 ms e pico 211,3 ms; emulação p95/p99 5,6/5,7 ms e pico 116,7 ms. Reanálise de log do autor |

O código de jogo foi amostrado e os módulos testados foram lidos antes da execução. Não foram importados bundles, scripts de instalação ou módulos nativos do ZIP. Cada teste headless confere uma propriedade delimitada em um seed. Tempo do relógio simulado, fps do vídeo e fps apresentado em GPU são medidas distintas. Os registros de [Titanic](tests-layout.jsonl) e [Crash Derby](tests-sim.jsonl) foram repetidos na rodada de origem e os pares coincidem byte a byte. Na rodada de fechamento, somente a auditoria de arquivo foi executada. Para réplica local, o auditor de arquivo usa apenas a biblioteca padrão do Python, lê o ZIP sem extrair e falha se o SHA, o número de entradas, a política de caminhos, o CRC ou a estrutura GLB diferirem.

```sh
python3 repositories/stefan-3d-ai/verify_archive.py "/caminho/GPT 6.3 Astra Tests.zip" "/caminho/recibo-stefan"
```

O script guarda o inventário e metadados, sem iniciar dependências de projeto. Os binários e os arquivos de cena permanecem na distribuição do autor. Validação de editabilidade dos .blend, compilação Unity, apresentação em GPU e qualidade artística por aceite seguem fora da prova.

## Identidade dos oito briefs

| Diretório | Bytes | SHA-256 de prompt.txt |
|---|---:|---|
| 01-astral-tiger | 16.983 | e6efc95fe5b5f0f1cefd0a85309dd717a829b7cb4fadae4730ffa32b5f1fe520 |
| 02-car-robot | 17.552 | bdc127873995ccaa5d61610c17aed7807ac2290aaa7afd9cf220d600a34f4ae6 |
| 03-grand-central | 17.265 | 7530cf63f42d4d07291453df32035189b69b9114ed6c663bfa989a5a34d851d3 |
| 04-excavator | 15.835 | 72e6f5370279b1260937c306762899e21a783ae61f63faa76eafe2c629690436 |
| 05-titanic | 20.409 | ccc92465711467a14f42f79fa5fe7a2c861a45ce7431502ddc71ccd4833da934 |
| 06-castle-rematch | 15.597 | 7b7958ae94a457dbeddde1fc0c7dc01d786a26261e7825e3307f553fc04681f0 |
| 07-tiger-run | 18.287 | 0c26625ed8172e2b805b99b7ad859a3db1b9497cd998574fcac30e5de1baf945 |
| 08-crash-derby | 14.731 | f9863b8cd1594e2db13b7a27f5b5f440df7ffcb9c4d2730c36bb5a5e9a41b82c |
