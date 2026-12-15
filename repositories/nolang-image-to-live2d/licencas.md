# NoLang Image-to-Live2D · proveniência, licenças e publicação

Inspeção estática e documental em 2026-12-15. Git e API confirmaram o HEAD de `main` em `6a9ce3780ba928a23b8ce045a6f6080ae877c7b4`. A consulta foi de páginas públicas e fontes. Nesta inspeção documental não houve aceite de termos, download de SDK, instalação, envio de imagem ou execução upstream. Os componentes exercitados separadamente, sem SDK, estão no [recibo da bancada](bench/results.json).

## Origem e evidência pública

- **Mavericks / NoLang.** A organização GitHub `mvrks-inc` corresponde à Mavericks, Inc., que declara desenvolver e operar NoLang. O repositório da Skill foi criado em 15/12 às 00h29 UTC, com cinco commits no histórico consultado de `yoinobit`. HEAD às 06h55 UTC ajusta links na PR #1. Não encontrei tag ou Release GitHub. O README marca **preview** e declara que a Skill é não oficial em relação ao Cubism. A PR informa 419 testes aprovados pelo autor. [Organização][org] · [Empresa][company] · [Histórico][commits] · [PR e testes relatados][pr] · [README][readme]
- **Blog.** O [tutorial solicitado](https://no-lang.com/blog/image-to-live2d-modeling), publicado em 15/12, documenta o plugin local via Codex, a troca de expressão e movimento no viewer e a etapa posterior de voz no NoLang. A publicação corporativa de 11/12 JST descreve a capacidade de **avatar em estilo Live2D** na aplicação web, empregando Nano Banana 3 para separar partes e mostrando a personagem oficial Sakuraba Himeri. É demonstração do SaaS. A publicação do SaaS não documenta exportação de MOC3. O tutorial do plugin a vincula ao fluxo local. O permalink no X com instruções de Codex foi recuperado via busca indexada. [Blog NoLang][blog] · [Publicação no X][xpost]
- **Rota de vídeo opcional.** `mvrks-inc/nolang-plugin` é o plugin e MCP que a Mavericks chama de oficial para o serviço de vídeo, HEAD observado `6c645ffb6b944716357e136c443ca8b4898b643e`. `image-to-live2d` produz e empacota o modelo localmente. O passo adicional de vídeo pede conta NoLang e autorização do MCP ou upload manual. Ausência de API key no MCP não estabelece ausência de franquia. [Guia local][getting] · [Página do serviço][nolang-plugin] · [Pino do plugin de vídeo][nolang-repo]

## Matriz de permissões separadas

| Operação | Evidência e condição | Encaminhamento Lia |
|---|---|---|
| Inspecionar e adaptar o código e a documentação da Skill | Apache-2.0 declarada e texto na raiz. §4 trata de redistribuição e avisos e §6 preserva escopo próprio de marcas. Não foi localizável `NOTICE` raiz. [Licença][license] · [Árvore][tree] | Avaliar as técnicas e receitas próprias com pino e atribuição. Conferir terceiros por componente antes de incorporar arquivos. |
| Reusar referências PNG, logotipo e vídeos | Quatro PNGs de referência na árvore. Não encontrei ficha específica de autoria, origem ou autorização para A-pose e mãos nos arquivos, README e guias. A A-pose serve de guia de pose/composição e o usuário fornece a arte de identidade. O logotipo NoLang integra o viewer. Vídeos do README ficam como demonstrações externas. [Assets][assets] · [Guia de A-pose][sheets] · [Viewer][viewer] | **Proveniência incompleta** para reutilizar imagens/recortes e demonstrações. Usar fixtures próprias. Marca tem escopo distinto. |
| Escrever MOC3 | `rigpack/binary.py` declara layout MOC3 4.0 e implementa o escritor. `build_avatar.py` chama esse serializador. O Editor e Core oficiais não são chamados no ponto da escrita. A origem do conhecimento do layout, uma referência pública, evidência de independência e autorização de uso não são identificadas no pin. A existência deste escritor não prova engenharia reversa do Core. [Escritor][binary] · [Chamada de emissão][build] · [Fluxo oficial de autoria][release] | **Referência estática.** Antes de incorporar, obter proveniência e esclarecer o uso pretendido junto ao titular. Pode-se progredir com raster, PSD e os formatos próprios do Forge/Avatar, mantendo a decisão MOC3 independente. |
| Testar/validar/renderizar com Native | Core Native e Framework fornecidos pelo SDK oficial, sem cópia no Git. A Skill pede Native 5 e biblioteca dinâmica por plataforma. A página exige aceitar Proprietary e Open Agreements. Live2D descreve avaliação e desenvolvimento sem licença *de publicação*, sob as duas EULAs. [Guia da Skill][sdk] · [Native][native] · [Fases oficiais][release] | **Gate de avaliação local.** Aceite pelo titular autorizado, com versão/arquitetura verificadas. Validar destino de qualquer material externo conforme as condições de “Publish”. |
| Reproduzir no browser | SDK Web opcional. Setup local pega Core JS do ZIP e compila Framework preservando licença. O HTML inclui MOC3, texturas e os demais arquivos referenciados como dados compactados/base64 e usa URIs e caminhos locais para Core e Framework. A documentação orienta manter o viewer privado. [Setup][web-setup] · [Emissão do HTML][viewer] · [Web][web] | **Gate de compartilhamento separado.** O HTML contém modelo recuperável e pode indicar caminhos locais apesar de não incluir o SDK. Entregar capturas sanitizadas e recibos com hash no handoff. |
| Redistribuir SDK ou publicar obra que o use | Proprietary v2.1 §§2, 5 e 6 controla publicação e o código marcado como redistribuível, sob condições da versão e do derivado. Open v1.4 §§2.2–2.3 e 5 controla distribuição do Framework, inclusive situações de destinatários licenciados ou sucessão ao acordo, e licença de publicação. Os textos japoneses são a referência interpretativa. [Proprietary 2.1][proprietary] · [Open 1.4][open] · [Planos][release] | **Gate de release e pacote.** Apache da Skill não cobre DLL, Core JS, Framework ou redistribuição. Determinar cenário, destinatário e a lista efetiva de arquivos da versão. |
| Engenharia reversa, uso de saídas e autoria | Proprietary §6.4 veda reverter, descompilar, desmontar ou descobrir o código-fonte do software abrangido. Proprietary §§6.7–6.8 e Open §§5.4 e 5.7 tratam de *service bureau* e de uso de saídas com software ou middleware concorrente ou potencialmente concorrente. Open §5.6 trata de distribuição sob licença incompatível. O fornecedor distingue autoria no Editor, render no SDK e publicação, e os acordos incluem proteção a criadores 2D. [Proprietary][proprietary] · [Open][open] · [Fluxo oficial][release] | **Parecer antes de combinar autoria e Core num produto/serviço.** A revisão precisa separar engenharia do software abrangido, escrita de formato e interoperabilidade. |
| Publicar aplicação com modelos indefinidos | **Expandable Applications** inclui obra que cria/usa número indefinido de modelos por adição ou combinação de dados, com exemplos de avatares, streaming e vídeo. O fornecedor exige análise e licença especial inclusive para pequenos/indivíduos com dispensa na publicação comum; em geral, aplicações inteiramente gratuitas não se qualificam, com exceções específicas. [Expandable][expandable] · [Proprietary §§1.5 e 2][proprietary] | **Gate de distribuição.** Classificar com Live2D como o Forge/Avatar/Studio aceita modelos externos, gera outros ou compartilha runtime antes de prometer publicação. Avaliação local de um modelo fixo é cenário distinto. |
| Exportar e transferir imagem, PSD ou modelo | Direitos de insumo, transformação, envio, uso de saída e distribuição são escopos separados. Amostras oficiais Live2D têm regras próprias em Open §5.5 e no acordo de materiais. Packager retém avisos como `copyright.txt`. [Empacotamento][nolang-pack] · [Open §5.5][open] · [Materiais][materials] | **Gate por asset.** Registrar autoria/provedor, versão, direitos de insumos e saída, restrições e hashes. Usar fixtures próprias no ensaio. |
| Enviar modelo a NoLang e produzir vídeo | Termos pessoais do NoLang §17 separam direitos de vídeos/slides, licenças concedidas ao serviço, integrações e termos de personagens/ilustrações. Permissões são condicionais ao uso e ao conteúdo. Skill empacota ZIP, e o guia oferece upload manual ou via agente autorizado. [Termos NoLang][nolang-terms] · [Guia do serviço][getting] | **Gate SaaS separado.** Não inferir permissão sobre a arte de entrada ou sobre material proprietário a partir da licença do plugin. |

## Codex, geração externa e Flow

- **Codex com imagem integrada.** O upstream instrui usar a função do agente quando disponível. Esse caminho pode prescindir de API key do usuário e depende do perfil, plano, limites e termos aplicáveis. Outros caminhos listados exigem chamadas OpenAI/Gemini com cobrança conforme provedor; o código tem default Gemini `gemini-3.1-flash-image`, sem que isso identifique um resultado ou qualidade verificada. Seu recibo traz modelo, prompt e SHA-256 de entradas e saída, sem incluir a chave. [Requisitos e configuração][readme] · [Providers no código][imagegen] · [Recibo][image-receipt] · [Termos OpenAI][openai-terms]
- **Entradas externas.** Contrato de PNG contempla `angles`, `expressions`, `wave`, `emphasize` e `excited`, produzidos a partir da mesma arte, e A-pose quando necessária. Aceita equivalentes existentes. Flow é candidato como origem manual de imagens adequadas e previamente autorizadas. O pino não contém integração Flow; o plano/modelo define disponibilidade e créditos. Conservar a identidade, posições da grade, lado, dedos, juntas e oclusões. [Contrato de folhas][sheets] · [Ajuda Flow][flow] · [Créditos por recurso][flow-credits]
- **Ensaio local de custo adicional zero.** Usar ilustração e PNGs próprios fornecidos ao teste, sem gerar de novo. Comparar preparação e QA em raster/PSD e manter versões aprovadas. A rotina PSD produz camadas raster editáveis. A entrega MOC3 corresponde ao runtime, com parâmetros, curvas e física em artefatos associados. A edição do rig num projeto Cubism não é demonstrada pela presença de PSD. [Escritor PSD][psd] · [Saídas do projeto][readme]

## Evidência preservada

| Arquivo no pin | SHA-256 |
|---|---|
| `LICENSE` | `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` |
| `scripts/rigpack/binary.py` | `da5bf1f056c52ceaec23f7c416b1d6f189e2f751a88d484b9e505a61d54aae0e` |
| `assets/a-pose.png` | `93e2781c0a37f5a889941cfb077d8ef0fe268a883ca2cbea905f1ce71b2fb062` |
| `assets/hands/hands.png` | `84ffab86ccb8e9b66c3bdb6c104d9d4e36d6f633c959b70cd112579bcb8c96db` |
| `assets/hands/point-side.png` | `4c78d36fada69597c1a3f66abed55a0e513029d5601a52c1568a236d16caac62` |
| `assets/hands/signs.png` | `d94e127e148f62c3656624d11f06749d662dfeb2fa0335b25c901b03b085ed0c` |
| `scripts/viewer/nolang-logo.svg` | `a27e8afc81ced609000440ba5dd54c121a2ea6a9f4a28c48353d7ae497f5727b` |

Os quatro PNGs não continham chunks EXIF/textuais de autoria na inspeção. Pillow, NumPy, FFmpeg via imageio-ffmpeg, libpng/Cairo, Zig e esbuild têm licenças de dependência que não se deduzem do Apache da Skill. Os hashes no lock confirmam identidade declarada dos pacotes e não substituem licenças e configuração de binários/codecs efetivamente distribuídos. Os textos de EULA consultados datam de 03/02/2025. A próxima entrega segura é uma bancada própria de entrada, raster/PSD e QA. O braço por runtime Live2D permanece condicionado às permissões acima. [Manifests de dependências][reqs] · [EULA proprietária][proprietary] · [EULA Open][open]

[org]: https://github.com/mvrks-inc
[company]: https://mvrks.co.jp/
[commits]: https://github.com/mvrks-inc/image-to-live2d/commits/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/
[pr]: https://github.com/mvrks-inc/image-to-live2d/pull/1
[blog]: https://note.com/note_maverick/n/n058d7d931667
[xpost]: https://x.com/sayhi2ai_jp/status/2132668567552479257
[nolang-repo]: https://github.com/mvrks-inc/nolang-plugin/tree/6c645ffb6b944716357e136c443ca8b4898b643e
[nolang-plugin]: https://no-lang.com/plugin
[nolang-terms]: https://no-lang.com/terms
[tree]: https://github.com/mvrks-inc/image-to-live2d/tree/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4
[license]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/LICENSE
[readme]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/README.en.md
[assets]: https://github.com/mvrks-inc/image-to-live2d/tree/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/assets
[sheets]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/references/five-sheets.md#L1-L51
[sdk]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/references/sdk.md#L1-L54
[web-setup]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts/setup.py#L444-L518
[viewer]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts/viewer.py#L131-L166
[binary]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts/rigpack/binary.py#L62-L117
[build]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts/build_avatar.py#L288-L324
[psd]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts/rigpack/psd.cpp
[nolang-pack]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/references/nolang.md#L145-L158
[getting]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/docs/getting-started.en.md#7-make-a-video-with-nolang
[imagegen]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts/imagegen.py#L18-L44
[image-receipt]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts/imagegen.py#L221-L234
[reqs]: https://github.com/mvrks-inc/image-to-live2d/tree/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts
[proprietary]: https://www.live2d.com/eula/live2d-proprietary-software-license-agreement_en.html
[open]: https://www.live2d.com/eula/live2d-open-software-license-agreement_en.html
[materials]: https://www.live2d.com/eula/live2d-free-material-license-agreement_en.html
[release]: https://www.live2d.com/en/sdk/license/
[expandable]: https://www.live2d.com/en/sdk/license/expandable/
[native]: https://www.live2d.com/en/sdk/download/native/
[web]: https://www.live2d.com/en/sdk/download/web/
[openai-terms]: https://openai.com/policies/row-terms-of-use/
[flow]: https://support.google.com/flow/answer/16353334?hl=en
[flow-credits]: https://support.google.com/googleone/answer/16287445?hl=en
