# Índice — Lia Design Foundation

---

> **Estado deste índice (2026-11-26).** É o primeiro documento da pasta, criado pela triagem dirigida do
> PerfectVector. Este índice **aponta**: o achado mora em `repositories/perfectvector/REPORT.md`
> (`LR-VEC-001`). Nada aqui é decisão de produto, e nada aqui vem de execução contra o serviço — a única
> medição desta rodada é local (VTracer 0.6.15, `data/testing/test-log.tsv` de 2026-11-26).

## 1. Pesquisa consolidada no Lia-Research

| ID | Tema | Relatório principal | Origem |
|---|---|---|---|
| `LR-VEC-001` | Vetorização raster→SVG como serviço (API + MCP): contrato, limites, preço, retenção e a proibição de avaliar as saídas | `repositories/perfectvector/REPORT.md` | triagem dirigida pedida pelo dono (2026-11-26) |
| `LR-FORGE-024` | O que "não enviar nada para fora" quer dizer na prática: um conversor local que prova, por checagem estática, que não há código de rede | `repositories/animama-avatar-converter/REPORT.md` | leitura do `check.mjs` na rodada Animama |
| `LR-LIC-002` | Proveniência de ativo (E3): o que tem de viajar junto com um SVG que sai do estúdio | `cross-project/licensing/ASSET-PROVENANCE.md` | `docs/T11-E3-ASSET-PROVENANCE-AND-CONTENT-VALIDATION.md` |
| `LR-LIC-005` | Licenças prontas: o que é permitido colar, e o que é cláusula de serviço (não licença) | `cross-project/licensing/READY-TO-USE-LICENSES.md` | derivado de 59 relatórios |

## 2. O handoff, em sete regras

Regras de produção de ativos vetoriais que esta pesquisa sustenta. Nenhuma exige contratar um serviço.

| # | Regra | Por quê (fonte) |
|---|---|---|
| R1 | **O vetor oficial é a fonte. Nada de identidade — publicado ou não — vai a um serviço de vetorização.** Nem "só para testar", nem com chave de teste | `PerfectVector:docs/api/privacy.md` §3: revisão humana de conversões recentes por "a small number of authorized staff"; §6: 48 h de retenção; `/product-facts.md`: editor on-line retém ≈3 meses |
| R2 | Vetorização automática **só** em material sintético de teste, em máquina local | é o único caminho que não cria dívida de contrato e continua reproduzível; executado assim nesta rodada (`LR-VEC-001` §8) |
| R3 | Depois de qualquer auto-traçado, **verificar cor e traço antes de publicar**: comparar cada `fill` com a paleta, medir o peso de traço fino, e conferir `viewBox`, grupos e nomes | medido em VTracer 0.6.15: `#FFFFFF` do fundo virou `#FEFDFD` (512 px) e `#FCECE7` (64 px); a linha de 1 px `#111111` virou `#646464` (distância 143,8 em RGB); nenhum SVG saiu com `viewBox`, `<g>`, `<title>` ou `fill-rule` |
| R4 | **Nenhum ícone abaixo de 100 px por lado passa por serviço externo** — nem que ele aceitasse: os tamanhos que importam ficam fora da porta | `PerfectVector:docs/api/limits.md`: lado entre 100 e 4.096 px, `422 invalid_image` fora disso; e 12 das exportações do único workspace de identidade legível são menores que isso: `Source/Symbol/Exploration-05/PNG/A1-Micro-{Cor,Mono}-{16,24,32,64}.png` (798 a 5.680 B), medidas na árvore em 2026-11-26 |
| R5 | Se um dia for preciso avaliar um vetorizador de terceiro, **evaliar o de código aberto, localmente**, e não o serviço: medir entrada sintética, com parâmetros registrados, e guardar o roteiro | o §10 do Terms do fornecedor proíbe usar saída/preview/metadado em "evaluation, benchmarking, … or dataset construction" e em "develop, improve, or validate any system that competes with or replicates the Service" |
| R6 | Gradiente, transparência e traço capilar **não se vetorizam**: viram outra imagem. São redesenho manual | medido: gradiente de 2 cores → **1** path de 1 cor (`#81628C`), SVG de 340 B; o auto-traçado "limpou" o arquivo apagando a intenção |
| R7 | Toda saída de terceiros entra no inventário de licença **como processo**, com o que ela é (auto-traçado) e não como desenho autoral | `LR-LIC-002` (proveniência E3) + o padrão do Animama: um arquivo por ativo, com licença e revisão registradas |

## 3. Precedentes medidos fora do PerfectVector

| Fato | Como foi medido (2026-11-26) | O que significa para a marca |
|---|---|---|
| O único workspace de identidade legível por esta sessão (`BloomRX/BloomStudios-Branding-Review-TEMP`) tem **23 `.svg`** (17 em `Source/`, 6 em `Exports/`), **42 `.png`** (12 pranchas `A1-Micro-{Cor,Mono}-{16…512}`), **7 `.md`**, **95** entradas, `main` @ `350891e0b8e2d7611ccd3bd0e556c8be2996254b` (2026-11-18) e **nenhum `LICENSE`** | `gh api repos/…/git/trees/HEAD?recursive=1` + `gh api repos/…/license` (404) | a cadeia de ativos da Lia está **sem licença declarada** — isso é dívida própria, anterior e independente de qualquer serviço externo; resolver é mais útil do que contratar vetorizador |
| `CODEX_HANDOFF.md` do mesmo repositório pede "Avaliar silhueta isolada, monocromática e legibilidade em 32 × 32 px" e lista `Exports/` + `Source/…/PNG/*-16/-24/-32/-64` | arquivo lido pela API | o critério de qualidade do projeto é **legibilidade em tamanho pequeno**, exatamente onde a API de vetorização não aceita entrar (piso de 100 px) e onde o auto-traçado mais deforma (R3, R4) |
| O próprio fornecedor de vetorização admite que não manteve benchmark pareado de fidelidade em suas páginas comparativas | `/blog/best-ai-vectorizers-2026`: "We did not complete a retained paired-output benchmark" | não existe "número do fornecedor" para confiar; a alternativa é medida local, e ela é barata (0,001–0,023 s por arquivo) |

## 4. Condições para qualquer serviço futuro (a lista que um "sim" teria de cumprir)

Se um dia a produção de ativos contratar vetorização externa, a lista de gates é a de `LR-VEC-001` §10,
aqui resumida na ordem em que cada item mata a proposta:

1. consentimento **escrito** do fornecedor para o modelo de uso (o §9 dos API Terms cobre oferecer o
   recurso aos nossos usuários; nada cobre usar as saídas para avaliar, treinar ou comparar);
2. canal **server-side** com chave nossa, nunca do usuário, e retransmissão de bytes com cópia
   imediata do SVG no projeto (o resultado do fornecedor morre em 24 h);
3. saída nos formatos que a marca usa — SVG **e** PNG/ICO **e** PDF vetorial (a API devolve só SVG);
4. nenhum piso de dimensão que exclude 16–64 px;
5. parâmetros expostos (suavização, cantos, número de cores, piso de mancha) — sem eles, o auto-traçado
   não é ajustável ao traço da Lia;
6. sem revisão humana dos envios e sem retenção após a entrega;
7. preço com aviso prévio e reembolso do crédito não gasto.

Nenhum dos objetos lidos nesta rodada passa nos sete. Os itens 4 e 5 são estruturais: não são
configuração que falte hoje, são o desenho do produto (o site aceita 17 formatos e entrega PDF/EPS/DXF/AI;
a porta programática aceita 3 formatos e devolve 1 tipo de arquivo).

## 5. Lacunas

| Lacuna | Situação |
|---|---|
| Fidelidade relativa entre serviços pagos e os vetores abertos | **NÃO MENSURÁVEL sem consentimento escrito** — o §10 do Terms do fornecedor proíbe avaliação/benchmark com suas saídas; registrado em `RESEARCH-INDEX.md` §6 |
| Retenção do editor on-line e da conta (≈3 meses / ≈30 dias) | **REPORTED** — está em `/product-facts.md` e `/docs/mcp.md`, não conferido na Privacy Policy do site (documento seguinte na fila) |
| Licença dos 23 `.svg` do workspace de identidade | **ABSENTE** no repositório (404 na API de licença); é pergunta de governança do produto, não desta base |
| Medição da alternativa aberta em escala real (VTracer + Inkscape 1.4.4 + Potrace 1.16 sobre os ativos da Lia, tudo local) | **PARCIAL** — 4 casos sintéticos medidos aqui; os binários `inkscape`/`potrace`/`autotrace`/`vtracer` não existem neste sandbox, e nenhuma imagem real da marca foi processada |

## 6. Handoff — recuperação interna (R33) e o estado de cada peça (R34, 2026-11-29)

A rodada 33 mediu **47** componentes primeiro-party na matriz (`audits/INTERNAL-RECOVERY-2026-11-28.md` §4 e
`data/inventory/internal-components-2026-11-28.tsv`), e a rodada 34 abriu uma linha por componente em
`data/inventory/internal-recovery-tracking-2026-11-29.tsv` com cinco estados separados — **pesquisa · recomendação · decisão de adoção ·
implementação · validação real**. A regra da casa vale: a pesquisa mede e recomenda, **não decide**
(`MISSION.md` §3), e nada aqui foi executado.

A frente Design Foundation aparece pela primeira vez com encaminhamento próprio na **Rodada 04** da issue
"Desktop e Foundation": fixture Chromium aprovada em 6 combinações de modo/janela com menu contextual, foco,
confirmação e eventos, e o aceite pedido em Electron com teclado, leitor de tela e múltiplos monitores
(WCAG 2.2). Estado: **pesquisa e recomendação fora desta base, implementação não iniciada** — `Lia-Design-Foundation`
segue **404** para esta sessão (medido na rodada 33 e reconfirmado no varrimento de 26 nomes), então não há
árvore para acompanhar.

O que a casa tem e é emprestável, medido: `E-E10` — o contrato de publicação e handoff de marca do
`BloomStudios-Branding-Review-TEMP` (`350891e0b8`, 77 blobs / 18.929.995 B; `BRAND_BRIEF.md`,
`PUBLICATION-MANIFEST.md`, `REFERENCE_INDEX.csv`) — hoje a única peça da casa que já descreve *o que sai
como marca* e *como se registra a saída*. Estado na régua: **AGUARDANDO** (0 registros em `decisions/`).

Some a isso a linha de acessibilidade medida no `Lia-Project`: **0** ocorrências de `a11y`/`accessib`/
`aria-`/`screen-reader`/`teclado` nos 686 blobs da `main`. Se a Foundation existe para definir padrão visual,
o WCAG 2.2 que a issue pede é o primeiro critério que ela pode escrever sem depender de nenhuma peça
proprietária.

**Guarda `DR-0024` — consolidação funcional, não fragmentação.** Esta seção tem **0** linhas com o `Design Foundation` como destino (0 delas marcadas transversais: uma implementação, vários consumidores), distribuídas por família em: nenhuma linha da matriz de recuperação tem a Foundation como destino. A diretriz aqui é não criar: WCAG 2.2 e padrão visual entram como **critério escrito**, não como módulo nem como dependência nova. Nenhum item proposto aqui cria módulo, app, serviço ou UI novo — os repositórios de origem (`3d-create`, `3d-sprite`, `ChibiCreate`, `animations-free`, `ComfyUI_Colab`) são **origem tecnológica, não fronteira arquitetural**, e projeto de jogo (`ProjectRacers`, `waifus`, `maidcafe`) é consumidor e ambiente de validação, nunca módulo. Releitura linha a linha em `data/inventory/internal-consolidation-map-2026-11-29.tsv` · política em `MISSION.md` §4.1 · decisão em `decisions/ACCEPTED/DR-0024-CONSOLIDACAO-FUNCIONAL-NAO-FRAGMENTACAO.md`.

## Atualização de transferência · 2026-12-10

[Plano por produto](../../audits/TECH-TRANSFER-2026-11-28.md#atualização-de-2026-12-10) e [matriz](../../ecosystem/CROSS-PROJECT-CAPABILITIES.md#5-reconciliação-de-2026-12-10). O gate se aplica às condições, revisão e ambiente da sua evidência.

## Transferência Meng To · 2026-12-11

Revisão por viewport e acessibilidade sob V1.2.0-FROZEN como referências P1. [Ficha LR-FORGE-055](../../repositories/mengto-skills/REPORT.md#6-ux-seleção-e-eficiência).

## Estado operacional · 2026-12-11

O manifesto de revisões do Stitch Design Hub e a transferência seletiva orientam o aceite por superfície. Acompanhar a D02 no Desktop e o gate visual no consumidor. [Reconciliação vigente](../../audits/TRANSFER-PACKAGE-2026-12-11.md#7-estado-dos-produtos-conferido-em-2026-12-11).

## LR-CMP-010 · radar dirigido 18/12

Detector de regressão visual comparado aos padrões de acessibilidade e às telas já aprovadas. [Radar e critérios de transferência](../../cross-project/gamedev/RADAR-X-2026-12-18.md)

- [LR-CMP-012 · radar de criadores](../../cross-project/gamedev/RADAR-PERFIS-2026-12-19.md) com ensaios e fronteiras de transferência.
