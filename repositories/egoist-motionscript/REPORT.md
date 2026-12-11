# egoist/motionscript · vídeo programático e render local

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-056` |
| Nome | egoist/motionscript (mos) |
| Tipo | CLI e skill para motion graphics programático |
| Fonte oficial | https://github.com/egoist/motionscript |
| Categoria | composição temporal, vídeo, shaders e automação de exportação |
| Projetos beneficiados | Forge, Studio, Agent Hub |
| Versão analisada | `main@5b57b79` e `v0.1.2@05cf16c33a5bcc0cea5e72949a7f7403f1583b93` |
| SHA completo | `5b57b790cb43a221b0ace1eb576f5797badbd123` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** |
| HEAD atual | `5b57b790cb43a221b0ace1eb576f5797badbd123` |
| Upstream conferido | 2026-12-11 · HEAD igual ao pin e issue #2 aberta com uma manifestação de terceiro |
| Licença | NOASSERTION. Incorporação de código, skill, releases e exemplos bloqueada |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | PARTIAL · sonda própria executada. mos NOT_RUN |
| Recomendação | **REFERENCE_ONLY** |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-11 |
| Última verificação | 2026-12-11 |
| Próxima revisão | 2027-01-11 ou publicação de licença |
| Confiança | Alta para fonte e issue verificadas, pendente para runtime e RX 580 |

## 1. Arquitetura e fronteiras

A CLI Go carrega entrada JS/TS/JSX/TSX, transforma JSX em chamadas de uma árvore de UI e instancia a composição no runtime moejs. O bridge oferece frame, intervalo de sequências, interpoladores, áudio, layout, imagens, desenho e shaders Kage. O módulo de render do MyGo rasteriza cada frame. O encoder nativo é selecionado separadamente. No Windows a rota documentada é Direct3D 11 para render e Media Foundation para encoding. No Linux o projeto declara Vulkan e GStreamer ou fallback. O código admite `--encoder ffmpeg` e pode recorrer a FFmpeg se a opção padrão for incompatível. Cross-build `windows/amd64` e publicação de checksums estão no workflow. Cobertura de driver, codecs, fallback e áudio seguem por validar no hardware alvo. [Manifesto e deps](https://github.com/egoist/motionscript/blob/5b57b790cb43a221b0ace1eb576f5797badbd123/go.mod) · [CLI](https://github.com/egoist/motionscript/blob/5b57b790cb43a221b0ace1eb576f5797badbd123/internal/cli/cli.go) · [Workflow](https://github.com/egoist/motionscript/blob/5b57b790cb43a221b0ace1eb576f5797badbd123/.github/workflows/release.yml)

## 2. Dependências

O binário agrega runtime, parser e tipos. O termo “zero-dependency” descreve o uso sem instalar Node/navegador por projeto. A cadeia de build inclui Go 1.27.3, moejs 0.1.1 (Apache-2.0), MyGo 1.0.0-beta.9 (MIT), moego 0.1.0-alpha.3 (MIT), x/image e transitivas de layout, imagem e áudio. Codecs e fontes disponíveis variam com o SO. Os três textos de licença foram conferidos nas tags. Uma futura distribuição requer SBOM, validação dos transitivos, fontes, meios de decodificação e detalhes dos codecs. [moejs](https://github.com/MoeForge/moejs/blob/b7f49c1f7e502a593d65d4cd9ae3a0b2c3bda070/LICENSE) · [MyGo](https://github.com/egoist/mygo/blob/a2ee2441a52726bc53281b41c80d349265b121e2/LICENSE) · [moego](https://github.com/MoeForge/moego/blob/4df47dc624748f466410cb824134f3bd6195bc19/LICENSE)

## 3. Comparação funcional

| Dimensão | mos | Remotion | Lia Forge |
|---|---|---|---|
| Autoria | TSX/JS limitado aos componentes, módulos locais e contexto expostos por mos | React, ecossistema web, componentes, player e templates. Render server-side via Chrome Headless Shell e encoders | Documento autoral, revisão, animação e receita existentes/planejados. A exportação de vídeo pode derivar da revisão e preservar trilhas editáveis |
| Preview, lote | `inspect --json`, `still`, `frames`, `preview`, `render`. Hot reload. Frame range e resolução/FPS sobrescrevíveis | Player/Studio e APIs de render de frame, mídia, múltiplos frames. Condições do Chromium, aceleração e fontes importam | Reutilizar fila supervisionada, receptor de diagnóstico e Comparison Lab. Começar com frames chave e manifesto |
| Shaders e composição | Kage, estilos nativos, áudio e motion blur. Render e encoding têm caminhos separados | CSS, Canvas, WebGL/WebGPU conforme configuração e navegador. Render em GPU e encoder também são capacidades diferentes | Uptime de preview, orçamento VRAM/RAM, ordem de composição, alfa e cor fazem parte do aceite. Não há equivalência presumida |
| Direitos e custo | Licença da CLI/skill/exemplos pendente | Termos próprios por usuário/organização e condições de distribuição. Conferir a edição e os encoders exatos em qualquer avaliação | Zero gasto nesta rodada. Padrão candidato é independente de ambos |

[Remotion](https://www.remotion.dev/docs/) · [GPU](https://www.remotion.dev/docs/gpu) · [Termos](https://www.remotion.dev/docs/terms) · [Dependências](https://www.remotion.dev/docs/acknowledgements) · [Plano do Forge Engine](https://github.com/BloomRX/Lia-Forge/blob/3d6f8a3/docs/FORGE-ENGINE-PLAN.md)

## 4. Agentes e integração

A skill embutida ensina o ciclo inspecionar → amostrar quadros → rever → renderizar. O loader compila e avalia composição para colher metadados em `inspect`, admite imports locais e absolutos e expõe funções de arquivo. Tratar essa operação como execução de código, inclusive em inspeção ou watch. Se autorizada depois, Studio só dispara com workspace explícito, arquivos locais de escopo restrito, sem segredos nem rede por padrão, limites de tempo/processo e retorno de diagnósticos. Hub descobre capacidade, valida permissões e consulta um recibo pequeno. Forge continua dono da timeline, material, exportação e proveniência. [Skill](https://github.com/egoist/motionscript/blob/5b57b790cb43a221b0ace1eb576f5797badbd123/internal/skill/SKILL.md) · [Loader](https://github.com/egoist/motionscript/blob/5b57b790cb43a221b0ace1eb576f5797badbd123/internal/runtime/loader.go)

## 5. Evidências de desempenho upstream

As microprovas upstream comparam MyGo bruto e a composição mos com setup fora do timer, 60 frames GPU e um worker. O ensaio de vídeo faz warm-up. Isso estima overhead do runtime de script em cenário do autor. O usuário da issue #2 relata ~3,4 s para 150 frames 1080p30 no M1 Pro, via Metal. As evidências não dão um comparativo com Remotion ou com Ryzen/RX 580. [Benchmarks](https://github.com/egoist/motionscript/blob/5b57b790cb43a221b0ace1eb576f5797badbd123/internal/runtime/bench_test.go) · [Issue #2](https://github.com/egoist/motionscript/issues/2)

## 6. Evidência independente de exportação

A [prova independente](../../cross-project/forge-engine/experiments/motion-signals/README.md#composição-quadro-de-revisão-e-carimbo-temporal) usa FFmpeg local. Ela comprovou duração igual de 3 s com 90 frames CFR ou 4 frames VFR e intervalo máximo de PTS de 33 ms ou 1 s, respectivamente. Usar CFR explícito em entregas editáveis ou submetidas a verificação por número de frame. VFR pode servir a consumo que preserve seus timestamps e aceite quadros retidos. O recibo deve declarar o modo, timebase, frame range, DIPs/pixels, cor, alfa, áudio e encoder. A prova mede apenas o harness, com CPU e dados próprios.

## 7. Protocolo Windows

Condicionado à licença e autorização. Usar Ryzen 5 5500, RX 580 8 GB e 16 GB RAM com Windows/driver registrados. Para cada backend, fixar hash da receita, fontes próprias, resolução, efeitos equivalentes, FPS, cor e encoding. Primeiro confirmar um still e os PTS da fixture em 320×180. Depois usar 1080p30 com trecho parado, movimento contínuo, shader e áudio próprio, cinco rodadas com startup frio e quente separados. Medir CPU/GPU real, RAM/VRAM pico, primeira prévia, p50/p95 por frame, duração do render/encode, tamanho e reexecução em CPU. Reabrir com ffprobe, comparar contagem, duração, áudio, enquadramento, cor e falhas, sem inferir GPU da flag. Em mos comparar `--renderer gpu`, `cpu` e `--encoder system --cfr` sob permissão. Para Remotion avaliar as condições do plano antes de testar a mesma carga. Em Forge executar pelos caminhos atuais de export e relatório, sem substituir pipeline ou ativar serviço.

## 8. Direitos e licenças

As árvores fixadas `main@5b57b79` e `v0.1.2@05cf16c` não contêm LICENSE/COPYING. O README e os manifestos não concedem licença explícita para o projeto. A classificação é referência técnica. Código, skill, demos e binários ficam bloqueados para cópia, adaptação, incorporação e redistribuição até uma licença compatível cobrindo o artefato pretendido. Permissões das dependências não se estendem a mos. [Árvore principal](https://github.com/egoist/motionscript/tree/5b57b790cb43a221b0ace1eb576f5797badbd123) · [Árvore da release](https://github.com/egoist/motionscript/tree/05cf16c33a5bcc0cea5e72949a7f7403f1583b93)

## 9. Acompanhamento upstream

A consulta original de 11/12 encontrou a issue #2 aberta e sem comentários. Na rechecagem de 11/12, continuava **aberta**, com um comentário de terceiro publicado às 14:18 UTC pedindo MIT ou Apache-2.0. O mantenedor ainda não respondeu nem publicou licença nas revisões verificadas. A dúvida sobre o direito de distribuição das saídas permanece aberta. Os direitos dos assets de entrada dependem da respectiva origem. [Comentário](https://github.com/egoist/motionscript/issues/2#issuecomment-7623328472)

## 10. Critério de promoção

Registrar rechecagem de estado, resposta do mantenedor, licença no commit/tag, cobertura de artefatos e termos de uso do resultado no próximo ciclo. [Issue upstream](https://github.com/egoist/motionscript/issues/2) · [Tag](https://github.com/egoist/motionscript/tree/v0.1.2)
