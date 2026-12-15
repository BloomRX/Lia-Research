# NoLang Image-to-Live2D · investigação P0 para Lia 2D

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-065` |
| Nome | NoLang Image-to-Live2D |
| Tipo | Repositório |
| Fonte oficial | https://github.com/mvrks-inc/image-to-live2d |
| Responsável | Mavericks, Inc. / mvrks-inc |
| Versão analisada | Preview do repositório, sem versão/tag de release observada |
| SHA completo | `6a9ce3780ba928a23b8ce045a6f6080ae877c7b4` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · commit solicitado, árvore e arquivos conferidos |
| HEAD atual | `6a9ce3780ba928a23b8ce045a6f6080ae877c7b4` |
| Upstream conferido | 2026-12-15 · commits e arquivos de main no pin |
| Categoria | Autoria de personagem 2D, rig paramétrico, Live2D e QA |
| Projetos beneficiados | Forge, Avatar 2D e Studio |
| Licença | Apache-2.0 na raiz. Assets, MOC3, Cubism SDK e distribuição têm gates próprios |
| Estado da pesquisa | PARTIALLY_TESTED |
| Resultado de execução | LOCAL_TESTS_PASS · fixture sintética, build parcial e compositor CPU |
| Recomendação | **ADAPT** · contrato de preparação e QA. MOC3 permanece referência técnica com gate de direitos. |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-15 |
| Última verificação | 2026-12-15 |
| Próxima revisão | Ao surgir nova versão do upstream ou autorização de bancada live no hardware alvo |
| Confiança | Alta para código e prova estática; generalização, playback SDK e Lia oficial em aberto |

## 1. Parecer P0

O ganho para a Lia 2D está em **formalizar a autoria e o aceite do mesmo candidato**. A ferramenta recebe PNG fonte, cinco folhas, medições e camadas, compila malhas e curvas específicas e pede verificação de parâmetros, alpha, oclusão, ponta dos dedos e resultado visual. O código resolve muito da montagem e verificação após a separação. Para chegar até lá, o agente ou autor ainda precisa gerar, selecionar, medir e corrigir material. [Inspeção do rig](rig.md) · [Contrato do upstream][sheets]

O braço B reproduziu build parcial com atlas, PSD de 15 camadas e estrutura MOC3 sem Core. A/C no compositor CPU do Forge isolaram como underpaint e correção localizada preservam repouso, retorno e pixels aprovados. A proposta é adotar esse contrato dentro do Workflow Engine e dos gates AV3b/AV4. A edição continua no Forge e a avaliação e reprodução no Avatar 2D. [Experimentos e reprodução](bench/README.md) · [Protocolo para Lia oficial](PROTOCOL.md)

## 2. Fonte, maturidade e fronteira do SaaS

Mavericks publica a Skill como preview não oficial em relação ao Cubism. Os primeiros commits públicos são de 15/12 JST, com o início na noite de 14/12 no horário de Brasília. Não são versões estáveis do pipeline. O tutorial solicitado mostra Codex com `image-to-live2d`, a personagem Yua, a troca de expressão e movimento no viewer e um passo separado para dar voz no NoLang. O artigo corporativo anterior sobre Nano Banana 3 descreve o SaaS de avatar em estilo Live2D. São evidências de superfícies diferentes. A possibilidade de export MOC3 no serviço não decorre dessa demonstração. O plugin oficial de vídeo NoLang é outro repositório e não é dependência do build local. [Histórico e licenças](licencas.md) · [Blog informado][blog] · [Fonte corporativa primária][blog-note] · [Comparativos do R5](../../cross-project/character-creation/GEMINI-X-2026-12-15.md)

## 3. Pipeline real e entradas

1. Preservar arte original. Caso precise corrigir pose, gerar derivado A-pose com a referência de identidade e um guia separado de pose. Confirmar cabeça a pés sem recorte, braços baixos, mãos/dedos e adereços assimétricos. O script não normaliza geometricamente uma pose arbitrária por si. O guia especifica triagem visual e limita iterações.
2. Produzir ou receber cinco PNGs com a mesma fonte. `angles` e `expressions` usam 3×3. `wave`, `emphasize` e `excited` usam 3×2 para repouso, subida, forma intermediária, pico, retorno e repouso. O documento exige câmera, vestuário e identidade consistentes. `notes.json` vincula SHA-256 de `source.png` e decisões de adoção. `check_sheets.py` verifica identidade do **arquivo fonte**, leitura PNG, duplicatas e notas e, com um run, ordenação de variantes por tracks. A etapa inicial aceita aparência inadequada e exige avaliação humana.
3. Registrar peças, paths, pivôs, limites, partes oclusas, contorno e vistas medidos em `project.json`. A rotina existente recorta por Cairo/libpng, Alpha/matte, paths e underpaint local ou usa partes transparentes registradas. Áreas ocultas complexas precisam de material autorado ou revisão. O binder gera PSD, atlas, meshes e keyforms com a declaração semântica disponível.
4. Compilar artefatos associados, empacotar e reabrir a mesma versão no Native em operação licenciada. Testar movimentos e rosto e preservar o build, a revisão e a decisão visual. O Web usa SDK separado e é opcional. [Folhas][sheets] · [Anatomia e limites](rig.md) · [Licenças e entradas externas](licencas.md)

## 4. Deformação, máscaras e rig

| Capacidade | Implementação no pino | Delta para Lia |
|---|---|---|
| ArtMesh e UV | Grade retangular por caixa alpha, 2 px de borda, células com duas faces, UV por página e deslocamento. Densidade por `step` e limite uint16 por parte. | Forge pode reaproveitar validação de winding, UV, áreas diversas e correspondência de máscara. A camada RasterRig do piloto é afim. Avatar precisa medir deformação de superfície no candidato nativo. |
| Parâmetros/keyforms | Cada warp/mesh armazena produto cartesiano das chaves de seus parâmetros vinculados. Rotação ocorre na geometria amostrada pelo warp. O helper bilinear lê o neutro para reconstrução e não é um runtime generalista. | Aproveitar vínculo de parâmetros e teste de cardinalidade. Evitar copiar grelha fixa ou propagação global de parâmetros antes de medir custo. |
| Rosto, olhos e cabeça | 9 vistas medidas, foreshortening no plano, warps locais e eixos separados de boca, olhar, pálpebra e sorriso. Regras específicas na cobertura do branco/íris e nas asas de cílios. | Reaproveitar landmark normalizado, proteção de parte aprovada e casos de piscar+sorriso+fala. Avaliar regressão de novos rótulos em AV3b. |
| Máscaras, oclusão, ordem | Íris em máscara, cortina/franja com regras por giro, paneis de manga que trocam visibilidade e ordem de draw nas chaves. A captura identifica quais passes foram aplicados. A prova dos triângulos no probe ocorre antes da física. | Adaptar como bindings ou constraints no modelo nativo, sem confundir máscara raster estática com clipping dinâmico. Glue geral, colisão 3D ou ordenação arbitrária não foram demonstrados. |
| Braços, dedos e IK | Braço e punho em cadeia, dedos com eixos curl/fan e imagens de variantes, otimização local de cotovelo, solver 2D para ponta com residual e limites de articulação. | P0 na bancada, registrar alvo alcançável, trajeto de ida/volta, mão correta e posição de manga/punho. Separar geometria e arte na rotação. |
| Física e roupas | Mechas e acessórios autorados, `physics3` com duas partículas móveis e bake amortecido em motion; roupas e equilíbrio usam curvas/warp e regras de overlap. | AV4 deve usar teste A/B bake vs live e controle de release/reset, múltiplos dt e sem dupla escrita do mesmo canal. A roupa do exemplo não é solver geral de tecido. |
| Gestos, reações, expressão e boca | Expressões têm valores e fades, motions validam ranges/loops e variantes discretas. Grupos `EyeBlink` e `LipSync`. Teste de fala do viewer é amplitude senoidal, com um eixo de abertura. | Manter visemas, áudio/português e composição semântica no Core/Avatar. Checar neutral, prioridade e retorno para evitar expressão apagando blink ou fala. |

[Referências de código por linha, detalhes e limites](rig.md)

## 5. Gates e edição incremental

`model_package.py` valida caminhos, extensão, limites declarados, unicidade, referências e JSON em ZIP, e retém avisos identificáveis. Para MOC3 verifica magic e tamanho mínimo. `run_probe.py` compila com Core/Framework Native para ler parâmetros, movimento, visibilidade, opacidade/ordem e triângulos invertidos nas curvas. `produce.py` compara stage, pacote, artefatos, marcas e contratos anteriores. `quality_gate.py` agrega pacote, folhas, arte, pixels e face/cabelo, com aprovação visual marcada como pendente. `guard_pixels.py` usa margens nas bordas, componentes na região de dedo vizinho e gaps persistentes na têmpora, preferindo alpha composto e tracking dos olhos. Os negativos locais exercitaram funções, sem fingir execução do gate integral. [Código de QA][gate] · [Prova](bench/README.md)

O contrato preserva camadas, eixos/ranges, variantes de mãos, marcadores, mechas, saída de física, movimentos e expressões existentes. O rebuild usa PNGs aprovados com `--parts`, um novo diretório e baseline por SHA. A contagem de features não garante que um pixel protegido se manteve. Ligar o gate semântico a máscara binária, diff por região e aprovação humana. NoLang conserva os dois rascunhos revisados mais recentes e só considera mais antigos da mesma família após 24 h, protegendo pins, referências e editáveis. A limpeza upstream fica como referência para preview de retenção no Lia, sem importar deleção automática. [Produção e retenção][produce] · [Evidência de código][retention] · [Protocolo](PROTOCOL.md)

## 6. Provas e hardware

| Evidência | Resultado | Limite |
|---|---|---|
| B · NoLang `--partial` | 15 PSD layers, 0 pixels distintos no composto estático, 1 atlas 512², 19 parâmetros, 8 expressões, 5 motions, pacote com física declarada | Sem rig de braços no build parcial, SDK ou aparência real do runtime. IK foi ensaiado por função para 31 alvos, separadamente. |
| A/C · compositor CPU RasterRig do Forge | 10 camadas, 31 amostras e repouso/retorno exatos. C recuperou 588 pixels revelados, fez 9 alterações dentro da máscara e 0 fora | Fixture com geometria e partes autorais. A comparação demonstra underpaint/preservação, não qualidade de geração/aprimoramento automática. |
| Windows 11 x64 | Upstream documenta PowerShell com Python 3.12+, MSYS2 UCRT64 C++17, libpng/Cairo, FFmpeg e Native, ou WSL2 Ubuntu. Relata setup e preview em PowerShell, com corpo/preview em macOS Apple Silicon e Linux x86-64. | Não houve benchmark no Ryzen 5 5500, 16 GB e RX 580. WSL2 e preview em outro hardware não comprovam performance no desktop do Lia. |

A execução local usou CPU, bibliotecas instaladas de runtime e headers em sysroot do workspace. 3,763 s e 195.628 KiB de RSS máximo do maior filho no B incluindo compilação. A/C ~135/136 ms para 31 frames de 160 × 192 em uma passada, sem equivalência de carga com build. Imagens geradas externamente mudam o custo fora do subprocesso. Para ordem de grandeza: um atlas RGBA 2048² cru é 16 MiB, 4096² é 64 MiB e 8192² é 256 MiB por página, antes de mipmaps, staging e RAM/VRAM do processo. Não usar essas estimativas como pico medido. Medir em alvo nos tamanhos 512/960/1536 e nos tamanhos de canvas aprovados, limitando inicial a uma produção pesada. [Receita e medições](bench/README.md) · [Setup oficial][readme]

## 7. Formato nativo Lia e interoperabilidade Cubism

No Forge preservar camada e fonte aprovadas, pivôs/landmarks, malha/UV, referências a controles semânticos, versão, máscara, curva e política de edição. No Avatar Core, definir avaliação/reprodução modular e bindings. O ZIP Cubism serve como entrega de runtime opcional, com representação compilada e grupos/IDs específicos. PSD produzido é editável para raster, sem serializar o projeto Cubism `.cmo3` nem garantir reconstrução do rig de um MOC3 arbitrário. Propor adaptador unidirecional de experimento com declaração de perda por campo somente se origem do escritor, termos/licença e prova Native o permitirem. Em interoperabilidade imediata, PSD/PNG + manifesto autoral e revisão visual são rotas comprováveis. [Comparação com Lia](lia-delta.md) · [Licenças](licencas.md) · [Decisões de interoperabilidade](PROTOCOL.md)

## 8. Diferenças frente ao catálogo Lia

O recorte comparativo usa NanoLive2D para avaliação e deformadores, Still2Rig/LangCore para intercâmbio PSD e reconstrução de camadas, Inochi2D como runtime modular, Rize2D como referência de parâmetro físico e PSD2Live como fluxo de autoria semelhante com evidência distinta. Registra onde existe prova/ficção de input e onde falta ver o candidato oficial. NoLang agrega contrato executável de ponta a ponta visual/numérico, prepara corpos completos e evidencia casos negativos, com dependência de gestão de material autorado e do runtime para a prova integral. [Matriz e links dos candidatos anteriores](lia-delta.md)

## 9. Licença e deltas para transferência

Apache-2.0 da árvore, proveniência incompleta de guias/mark, proveniência técnica do layout MOC3 ausente no código e termos separados Native/Web. O caminho profissional começa com formatos autorais, atlas e PSD, sem carregar a saída Cubism na cadeia de produção. Avaliar compatibilidade, autoria/licença de aplicação expansível, condições de distribuição e APIs separadamente. O viewer Web embute o modelo recuperável e revela paths locais. Usar evidência de imagem/recibos sanitizados. [Matriz completa de direitos e EULAs](licencas.md)

- **P0 Forge.** Acrescentar ao protocolo de preparação já existente chaves semânticas das peças, landmarks, máscara, vínculo de fonte, hash e casos negativos de cobertura. Reabrir com imagem autorizada e preservar 0 pixels fora da máscara.
- **P0 Avatar 2D.** Usar fixture pequena para canto do olho, piscar combinado, fala independente, têmpora e retorno ao neutro, no formato nativo. Validar no mesmo candidato e manter avaliação desacoplada do editor.
- **P1 AV4.** Encadear testes de raiz/ponta, bake/live, acessórios e roupa, com dts, perda de captura, reset e alteração de parâmetros registrados.
- **P1 Studio.** Receber comandos, versões, aprovação visual e hashes de arte/pacote/preview. Reusar ferramentas atuais de retenção e checklists. Evitar rotas automáticas de geração com custo e aceite de licença.
- **P2 Cubism.** Ensaio de interoperabilidade autorizado, régua por arquivos, render no Native e revisão visual pelo titular. Publicação SDK/app é gate próprio. [Handoff para coordenação](PROTOCOL.md)

## 10. Evidências e fechamento

Hash de fontes e dependências críticas na ficha de direitos, recibos dos testes no Research e pinos no índice. A Lia oficial usa fichas que não estavam acessíveis no workspace, e o ensaio usou desenhos próprios. Contagem de testes executados de upstream `self_test.py` foi 16, em separado das outras suítes relatadas pelo autor. Geração paga, aceite de EULA, alteração de produto e instalação global ficaram fora das execuções. Tokens, chamadas de modelo, effort e custo no runtime de pesquisa `not_reported`. Gates visual oficial, SDK Native/Web e homologação Windows permanecem em aberto. [Resultados estruturados](bench/results.json) · [Restrições de arte Lia](lia-delta.md) · [Protocolo](PROTOCOL.md)

[blog]: https://no-lang.com/blog/image-to-live2d-modeling
[blog-note]: https://note.com/note_maverick/n/n058d7d931667
[readme]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/README.en.md
[sheets]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/references/five-sheets.md
[gate]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts/quality_gate.py
[produce]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/references/produce.md
[retention]: https://github.com/mvrks-inc/image-to-live2d/blob/6a9ce3780ba928a23b8ce045a6f6080ae877c7b4/skills/image-to-live2d/scripts/retention.py
