# three.js (r187) — a biblioteca que os agentes já usam como língua-alvo: o `llms.txt` de primeira mão, 836 páginas de API em Markdown, o bundle que não encolhe tanto quanto se espera, e os Skills/MCP que giram em volta

[Conferência incremental de 16/12/2026](../../cross-project/gamedev/RADAR-GAMEDEV-2026-12-16.md#engines-formatos-e-bibliotecas). O pino e os testes originais desta ficha mantêm seu escopo.

| Campo | Valor |
|---|---|
| ID | `LR-STUDIO-013` |
| Nome | `mrdoob/three.js` — biblioteca JavaScript 3D multi-navegador (WebGL + WebGPU), com `examples/`, `docs/` gerados, `manual/`, `editor/` e um runtime alternativo por node graph (TSL) |
| Tipo | biblioteca de runtime (sem dependências de execução) que **também** publica documentação, exemplos e um artefato npm contendo o `src/` |
| Licença | **MIT** — `LICENSE` lido no arquivo do snapshot (21 linhas, `Copyright © 2010-2026 three.js authors`); **sem `NOTICE`**; licenças de terceiros vivem espalhadas na árvore (`examples/jsm/misc/SculptGL.LICENSE.txt`, `examples/fonts/LICENSE`, `examples/fonts/droid/NOTICE`, `docs/scripts/prettify/Apache-License-2.0.txt`, licenças por modelo em `examples/models/**`) |
| Categoria | studio (motor de renderização para apps web) com pé em forge (pipeline de ativo 3D) e em agents (superfície de Skill/MCP) |
| Projetos beneficiados | Lia Studio (viewer/preview embutido), Lia Forge (export, look-dev, inspeção de camada), Lia Agent Hub (o padrão de docs para agente e o MCP Apps) |
| Fonte oficial | https://github.com/mrdoob/three.js · https://threejs.org/ (docs, manual, examples, `llms.txt`) |
| Responsável | **Ricardo Quesada** (`mrdoob`) + **2.638 contribuidores** contados pela API (`contributors?per_page=1&anon=true`, `Link: …page=2638; rel="last"`); org não: pessoa física com comunidade em volta — o único `@npmUser` do pacote é maintainer de publicação |
| Versão analisada | tag **`r187`** (npm `three@0.187.0`, publicada 2026-10-30T08:09:24Z) |
| Estado da pesquisa | TESTED |
| Resultado de execução | PARTIAL — o `npm install --ignore-scripts`, o `npm run build` (rollup), o `npm run lint-core` (eslint), o `npm run test-treeshake` e o gerador de docs `node utils/llms/build.js` rodaram aqui, com o resultado comparado **byte a byte** com o que está versionado; `test-unit`, `test-unit-addons`, `test-e2e` e qualquer afirmação sobre **imagem na tela** não rodaram (exigem Chromium via Puppeteer, e o binário não é baixável deste sandbox) |
| Recomendação | ADAPT — a biblioteca em si é decisão de adoção (eMIT, madura, zero dependências); o que a pesquisa traz de concreto é o **padrão de superfície para agentes** (um `llms.txt` gerado do JSDoc, com orçamento de palavras e portão de reprodutibilidade) e o **inventário de Skills/MCP** em §8, que estava cego nesta base |
| Decisão de adoção | — nenhuma registrada (fora da autoridade desta base) |
| SHA completo | `7e89746a687bb88271253698fa108b1dd59825d0` (o objeto de tag anotada é `456a78fd22f4ce11d929fd62c8579b83be06008a`) |
| Proveniência do SHA | **CONFIRMADA** — `gh api repos/mrdoob/three.js/commits/r187` em 2026-11-28; o tarball baixado de `codeload…/tar.gz/refs/tags/r187` (374.823.589 B) descompacta em 6.471 entradas / 578 MB com `package.json` `version: 0.187.0` |
| HEAD atual | `964dce8ad33612b0f3b700da0d12b46420508301` em `dev`, 2026-11-27T18:37:23Z — **285 commits à frente de `r187`** (`compare/r187...dev.ahead_by = 285`); `HEAD ≠ SHA analisado` por desenho: a análise é de tag, não de ponta |
| Upstream conferido | 2026-11-28 — releases/tags, npm registry, árvore do commit, `.github/workflows`, issues/PRs por API; nada mudou desde a análise (análise feita nesta rodada) |
| Proveniência do conteúdo | **árvore inteira lida localmente** (tarball do tag, sem `node_modules` baixado por fora) + pacote npm publicado inspecionado (`three-0.187.0.tgz`, 1.277 entradas) + 5 repositórios do entorno abertos por API |
| Data | 2026-11-28 |
| Última verificação | 2026-11-28 |
| Confiança | **Alta** para tudo que foi medido neste sandbox (rótulos `MEASURED`/`CONFIRMED` em §13); **média** para as contagens de repositório vizinho no §8, que são de API e não de suíte executada — exceto `img2threejs`, suíte que eu rodei |
| Próxima revisão | 2027-01-27 |

---

## 1. O que a base já tinha sobre three.js — e por que faltava o objeto

Grep por `three|threejs|WebGL` em 221 `.md` devolve **cinco** lugares onde three.js aparece, e nenhum deles é sobre three.js:

| Onde | O que a base afirmou | O que isto muda |
|---|---|---|
| `LR-STUDIO-006` (`gamedev-skills/awesome-gamedev-agent-skills`) | `skills/web-engines/` com "Phaser 4.2, PixiJS 8.22, **three.js r187**" e a linha de confirmação *"versões pinadas são releases reais"* | Confirmado e detalhado: são **3** Skills de three.js (`threejs-scene-setup`, `threejs-materials-lighting`, `threejs-gltf-loading`) e eu li a primeira por dentro (§8.3) |
| `LR-STUDIO-012` (`witnesstodark/mr-mak-workspace`) | o skill vendorizado `img2threejs` (Apache-2.0) com **1.418 testes, 2 falhas, 64 skipped, 139 s** e a falha de frontmatter | O upstream tem direito próprio e foi **executado** aqui: **1.416 testes, 0 falhas, 64 skipped, 71 s** no tag `v2.0.1` — ver §8.4 para a conciliação dos dois números. A licença dele a base já tinha lido na origem em 2026-11-22 (`projects/lia-studio/INDEX.md` §5); o que faltava era o resto |
| `LR-UI-006` (`raymond-van/animama`) | `three ^0.182.0`, `@pixiv/three-vrm ^3.5.5`, `three.quarks ^0.17.1` na tabela de dependências | Faltava a única coisa que faz esse pin significar alguma coisa: com `0.x`, `^0.182.0` significa **`>=0.182.0 <0.183.0`** — o Animama não pode receber r187 sem bump deliberado (§5.3) |
| `LR-FORGE-020` (`nanocle/Charakuru`) | `public/vendor/THREE-LICENSE.txt` + 4 notas de terceiros conferidas | three.js não tem `NOTICE` e não impõe atribuição; o que *tem* é licença por arquivo de terceiro na árvore (§7) |
| `LR-FORGE-025` (`shinshin86/still2rig-psd`) | o padrão "Skill que contém números de tolerância é verificável, mas acopla ao código" | three.js é o **terceiro polo** dessa discussão, e o `img2threejs` é o quarto: a Skill-router que proíbe a si mesma de duplicar o contrato (§9) |

**Nada nesta base media o próprio three.js.** A rodada anterior tinha registrado `ADAPT` para cinco consumidores da biblioteca sem nunca ter aberto a biblioteca — é exatamente o tipo de lacuna que `governance/INVESTIGATION-PROTOCOL.md` Etapa A/B chama de "presumir capacidade pelo ecossistema".

## 2. O objeto medido

| Grandeza | Valor | Como foi medido |
|---|---|---|
| Estrelas · forks · watchers · issues abertas | **119.572 · 37.057 · 2.523 · 402** | `gh api repos/mrdoob/three.js` em 2026-11-28 |
| Criado · último push | 2010-03-23 · **2026-11-27T18:50:23Z** (dia anterior à medição) | API |
| Branch padrão | **`dev`** (não `main`/`master`) | API `default_branch` |
| Commits em `dev` | **48.717** | `Link: …page=48717; rel="last"` na listagem paginada de commits |
| Contribuidores | **2.638** | `contributors?per_page=1&anon=true` |
| Releases no GitHub · no npm | 30 releases no GitHub (só as recentes têm *release page*); **315 versões** no registry desde `0.54.0` (2012-12-07) | `releases?per_page=12` · `npm view three versions` |
| Cadência dos últimos 12 tags | r176 2025-04-23 · r177 05-30 · r178 06-30 · r179 08-02 · r180 09-03 · r181 11-19 · r182 12-10 · r183 2026-02-20 · r184 04-16 · r185 07-01 · r186 09-24 · **r187 10-30** | API, ordenado |
| Hotfix dentro de um release | `0.185.1` (2026-07-01) e `0.186.1` (2026-09-24) existem ao lado dos `.0` | `npm view three time` |
| Tamanho do repositório | **1.708.674 kB** declarado · 578 MB extraídos · 6.471 entradas no tarball | API `size` · `du -sh` · `tar -tzf \| wc -l` |
| Pacote npm publicado | `three-0.187.0.tgz` **4.795.351 B** comprimido · `dist.unpackedSize 21.030.536 B` · **1.277 entradas** (6 em `build/`, 510 em `examples/jsm/`, o resto em `src/`) | `npm view three dist.*` + download + contagem no tarball |
| **Dependências de execução** | **zero** — não existe campo `dependencies` no `package.json`; 17 `devDependencies` | arquivo lido |
| Restrição de Node | **nenhuma** (`engines` ausente no `package.json` do three.js) | arquivo lido |
| Alvo de navegador | `browserslist: ["> 1%, not dead, not ie 11, not op_mini all"]` + `eslint-plugin-compat` no lint | arquivo lido |

## 3. A superfície para agentes — o achado central

O three.js **tem um `llms.txt` na raiz do repositório**, e ele não é um arquivo de marketing:

```
# Three.js
> Three.js is a cross-browser JavaScript library for creating 3D graphics using WebGL and WebGPU.
See the full documentation for LLMs at: https://threejs.org/docs/llms.txt
For complete inline documentation including TSL: https://threejs.org/docs/llms-full.txt
```

274 B, cinco frases, zero promessa. Dentro de `docs/` estão os dois arquivos que importam: `llms.txt` (**5.404 B / 159 linhas**) e `llms-full.txt` (**378.970 B / 8.596 linhas**), e os dois são **versão derivada**: `package.json` define `"build-docs": "jsdoc -c utils/docs/jsdoc.config.json && npm run build-llms"` e `"build-llms": "node utils/llms/build.js"`.

O que `utils/llms/build.js` faz, lido (648 linhas):

1. pega a **versão** de `package.json` e a injeta nos exemplos que o modelo vai copiar (`three@0.187.0` aparece no import map recomendado);
2. lê `tsl/content/Guide.md` e achata os marcadores `<page name="…">` em cabeçalhos `##`;
3. converte **cada uma das 836 páginas HTML de API** em Markdown com Turndown (`filter: ['pre']` força cerca de código a `js`; `H3.name` vira `### <assinatura>` limpa de âncora; `span.type-signature` vira ` : <tipo>`);
4. escreve `llms.txt` (raiz), `docs/llms.txt` e `docs/llms-full.txt` + `docs/pages/{Name}.html.md`, **apagando os `.md` órfãos** da build anterior.

A parte que a Lia deveria imitar não é o arquivo, é o §"Instructions for Large Language Models" que abre os dois — cinco seções curtas, e a primeira é uma **correção de alucinação**:

> `### 1. Use Import Maps (Not Old CDN Patterns)` — *WRONG*: `<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js">` · *CORRECT*: import map apontando para `three@0.187.0/build/three.module.js` e `three/addons/`

Ou seja: o projeto **identificou o padrão exato que os modelos repetem errado** (o CDN de `r128`, congelado em 2021) e publicou a negação dele no arquivo que o agente lê antes de escrever código. Seguem-se `### 2. Choosing Between WebGLRenderer and WebGPURenderer`, `### 3. TSL`, `### 4. NodeMaterial Classes (for WebGPU/TSL)`, depois `## Getting Started`, `## Renderer Guides`, `## Core Concepts` e `## Essential API` com **45 links** no total (25 deles em "Essential API": `Object3D`, `BufferGeometry`, `Scene`, `PerspectiveCamera`, `WebGLRenderer`, `WebGPURenderer`, `Mesh`, `InstancedMesh`, `Group`, três materiais, três geometrias, quatro luzes, `TextureLoader`, `GLTFLoader`, `OrbitControls`, `TransformControls`, cinco tipos de matemática).

E há o que o three.js **não** faz, medido por ausência: nenhum `AGENTS.md`, nenhum `CLAUDE.md`, nenhum `.cursor/` na raiz — mas `.gitignore` linha 1 é **`.claude/`**, e `.github/` contém um revisor de PR configurado (`Copilot code review`, ativo na listagem de workflows). O projeto aceita agente como *contribuidor* e o documenta como *leitor*; não adota um harness de agente como parte do produto.

## 4. Superfície de API e o custo real do bundle (medidos, não estimados)

| Grandeza | WebGL (`three`) | WebGPU (`three/webgpu`) | TSL (`three/tsl`) | core |
|---|---|---|---|---|
| Símbolos exportados, medido por `import` em Node | **443** | **637** | **819** | 448 |
| `build/*.js` versionado | `three.module.js` 658.900 B | `three.webgpu.js` 1.350.894 B | `three.tsl.js` 1.065.544 B | `three.core.js` 1.474.799 B |
| gzip do mesmo arquivo | **129.337 B** | 264.536 B | 210.828 B | 289.875 B |

- `build/three.cjs` tem **631 B**: é um *shim* de `require` para o ESM, não um segundo build.
- `WebGPURenderer` e `NodeMaterial` **não existem** em `three` — `import { WebGPURenderer } from 'three'` dá `undefined` (medido); o specifier é `three/webgpu`. É o tipo de erro que um agente comete por treinar em docs de 2022, e o `llms.txt` trata disso na seção 2.
- `exports` mapa: `.` , `./examples/fonts/*`, `./examples/jsm/*`, `./addons`, `./addons/*`, `./src/*`, `./webgpu`, `./tsl`. **`./src/*` é exposto** — um consumidor pode importar o arquivo-fonte de um subsistema; é flexibilidade e é contrato não estável ao mesmo tempo.
- O `files` do `package.json` é `[build, examples/jsm, LICENSE, package.json, README.md, src]`. **Consequência medida:** o tarball publicado **não** contém `examples/fonts/` nem `docs/` — o subpath `./examples/fonts/*` declarado em `exports` só resolve num checkout, não no pacote npm (0 ocorrências de `fonts`/`docs` nas 1.277 entradas). As 836 páginas `.md` de API, portanto, **não chegam ao desenvolvedor via `npm install`**: quem quiser o corpus local tem que baixá-lo do site ou do repo.
- Custo de "usar pouco", medido com o próprio portão do projeto (`npm run test-treeshake`, 5 entradas): o fixture `test/treeshake/index.js` são **21 linhas** de hello-world (`PerspectiveCamera` + `Scene` + `WebGLRenderer` + `setAnimationLoop`) e produz **520.080 B min · 124.494 B gzip** contra **783.569 B · ?** do bundle completo. Em WebGPU: 793.188 B min / 211.543 B gzip contra 1.119.102 B. **Árvore de grafo de cena não treeshakeia**: o piso de um app three.js é ~¾ do tamanho da biblioteca.

## 5. A API em movimento — e como o projeto trata isso

1. **`REVISION = 187`** é uma constante de string no build, lida em runtime. Os exemplos do repo e o `manual/` são a fonte de verdade do que está vigente *naquele* revision.
2. **17 anotações `@deprecated since rNNN`** vivem em `src/`, e **16 das 17 nomeiam o substituto** no próprio texto (`@deprecated since r186. Use \`PCFShadowMap\` instead.`). O intervalo coberto é r181…r187 — seis releases de aviso prévio visíveis no código. **Não há política escrita de deprecação**: `grep -i deprecat` em `README.md`, `.github/CONTRIBUTING.md` e `docs/*.md` devolve zero ocorrências; a política é o costume + o JSDoc. Registro como fato, não como crítica: é a forma como a maioria dos consumidores descobre que precisa migrar.
3. **Caret em `0.x` é uma jaula**: `^0.182.0` = `>=0.182.0 <0.183.0`. Isso vale para o `three ^0.182.0` que a base registrou no `LR-UI-006` (Animama) e para o `three ^0.181.0` do exemplo oficial de MCP (§8.1), que por isso resolveu **`0.181.2`** aqui, e não 0.187.0. Um pin de three.js é, na prática, um pin de *release*; "sempre a última versão" (que o `llms.txt` pede no import map CDN) é incompatível com `^0.1xx`.
4. **285 commits separam `r187` de `dev`** em 29 dias (~10/dia). Com essa velocidade, a conclusão operacional é a que o `threejs-scene-setup` do `LR-STUDIO-006` já escreve: *"Read the installed `three` version first; addons, defaults and deprecations move every release."*

## 6. Testes, CI e os portões que viraram política de repositório

| Portão | O que ele faz | Por que importa para a Lia |
|---|---|---|
| `CI` (`ci.yml`) | `npm ci` → `npm run lint` → `test-unit` → `test-unit-addons` → `test-e2e-cov`; job separado roda **E2E em 5 shards** sob `xvfb-run` com **`mesa-vulkan-drivers` instalado** para o Chrome headless ter Vulkan, e sobe artefatos de screenshot | O teste de render existe, é caro, e é *sharded* — ninguém finge que render é barato |
| `CI` `paths-ignore` | PR que só toca `build/**`, `docs/**`, `files/**` **não roda CI** | Consequência: os artefatos versionados podem mudar sem verificação de suíte — ver o próximo ponto para o porquê de isso ser seguro aqui |
| `Protected Folders Check` | se um PR que não seja de OWNER/COLLABORATOR toca `build/**` ou `docs/**`: **erro** com `"The 'build' and 'docs' folders are auto-generated and cannot be modified in PRs"` | **Isto é a chave** da reprodutibilidade de §7: o artefato é versionado *por decisão*, e a edição humana dele é bloqueada por workflow, não por costume |
| `Read size` + `Report size` | o primeiro roda no PR em modo read-only, faz `npm run build`, `npm run test-treeshake`, `terser`+`gzip` do core e mede 6 números; o segundo roda em `workflow_run` e **comenta no PR** | Separação de privilégio para PR de fork, documentada no arquivo com a referência ao estudo do GitHub Security Lab ("preventing pwn requests") — o padrão correto, com a citação da fonte dentro do YAML |
| `Report E2E` | em `workflow_run`, faz push de screenshots para a branch `e2e-screenshots` só para poder embutir a imagem no comentário | O resultado de render é tratado como evidência, não como log |
| Actions pinadas | `actions/checkout@3d3c42e5… # v7`, `setup-node@949feb24… # v7`, `upload-artifact@cf430e03… # v7` — SHA completo com anotação legível | Mesma disciplina que a base elogiou no `LR-FORGE-025` (`pinnedRevision`), aqui num projeto com 2.638 contribuidores |
| `permissions:` | `contents: read` no CI, `{}` no protected-folders, `pull-requests: write` **só** no job que comenta | Escopo mínimo por job, não por repositório |
| Cobertura de exemplos | `test-e2e-cov` usa `examples/files.json`: **621 exemplos registrados** em 14 categorias contra **622 `.html`** no diretório — a diferença é exatamente `index.html` (o visualizador) | "Todo exemplo conhecido tem de estar na lista" é um portão de *inventário*, e é barato |
| **WebGPU > WebGL nos exemplos** | `webgpu 243` × `webgl 221` · `webgl/advanced 48` · `webgl/postprocessing 26` · `webxr 27` · `physics 13` · `webgl/tsl 4` | A migração de backend é visível na contagem de arquivos, não só no roadmap |

## 7. O que eu executei, com a comparação byte a byte

Nível 2 aplicado a uma biblioteca exige uma pergunta diferente de "os testes passam?": **o artefato versionado bate com o artefato gerado?** Rodei no snapshot do tag `r187`, Node v22.22.3, sem navegador, sem GPU.

| Etapa | Resultado |
|---|---|
| `npm install --ignore-scripts` | ok, 179 pacotes, **sem falha**; sem a flag, o `postinstall` do `puppeteer@25` tentaria baixar Chromium (fora da allowlist) — `allowScripts: {puppeteer: true, fsevents: true}` no `package.json` declara a intenção de rodar script |
| `npm run build` (rollup, 2 passes) | **6,85 s** e dois logs de 3,4 s / 3,1 s |
| `build/` regenerado × `build/` versionado | **6 de 6 arquivos byte-identitários** (`three.cjs` 631 B · `three.core.js` 1.474.799 · `three.module.js` 658.900 · `three.tsl.js` 1.065.544 · `three.webgpu.js` 1.350.894 · `three.webgpu.nodes.js` 2.390.925) |
| `npm run lint-core` (eslint 10 sobre 758 arquivos de `src/`) | **limpo, 12,56 s**, zero findings |
| `node utils/llms/build.js` | **3,22 s** → `Generated llms.txt files for Three.js v0.187.0 · 836 doc pages converted to .md` |
| `docs/llms.txt`, `docs/llms-full.txt`, `llms.txt` × versionados | **3 de 3 byte-identitários** (`cmp`) |
| `docs/pages/*.html.md` × versionados | **836 de 836 idênticos** — `diff -rq orig/pages docs/pages` devolveu **0** linhas |
| `npm run test-treeshake` | roda os 5 bundles de `test/treeshake/`; números em §4 |
| Smoke em Node (`build/three.module.js` importado) | `REVISION 187`; 443 exports; `SphereGeometry(1,16,12)` → 221 vértices / 1.056 índices; `scene.toJSON()` → 2.184 B com `metadata,geometries,materials,object`; `getWorldPosition` correto; 2.000 × `applyMatrix4` em 3 ms |
| `npm run test-unit` | **BLOCKED** — `ChromeLauncher.resolveExecutablePath` lança antes de qualquer teste (pilha em `test/unit/puppeteer.unit.js:85`); sem Chromium baixável aqui, nada de render foi verificado |

**Leitura do resultado:** o three.js é o raro caso em que o bundle publicado, o bundle do repositório e a documentação que o agente lê são **a mesma função determinística do código-fonte**, e isso é garantido por workflow (protected folders), não por disciplina de release. Uma base de pesquisa que versiona dados derivados (o `catalog/catalog.tsv` daqui, por exemplo) tem neste objeto o par positivo mais barato de imitar: *gerador + portão de proibição de edição manual + comparação byte a byte*.

## 8. Skills, MCPs e plugins ao redor do three.js (o inventário)

Nada disto estava na base. Cada linha foi aberta por API ou executada; o rótulo diz qual dos dois.

### 8.1 O servidor de three.js do próprio projeto MCP — executado aqui

| Campo | Valor |
|---|---|
| Pacote | `@modelcontextprotocol/server-threejs@2.0.4` (publicado 2026-10-27, MIT) |
| Origem | `repository: git+https://github.com/modelcontextprotocol/ext-apps.git`, `directory: examples/threejs-server`, `_npmUser: ochafik-ant` (Anthropic), maintainers com dois `@modelcontextprotocol.io` |
| O que é | exemplo oficial da extensão **MCP Apps** — "standard for UIs embedded AI chatbots, served by MCP servers" (`ext-apps`: ★3.167, 448 forks, criado 2025-11-21, licença **NOASSERTION** detectada pela API) |
| Contrato medido | `initialize` → `serverInfo {name: "Three.js Server", version: "1.0.0"}` · **2 tools** · **1 resource** `ui://threejs/mcp-app.html` com `mimeType: text/html;profile=mcp-app` · 0 prompts |
| `show_threejs_scene` | descrição de 247 caracteres terminando em *"Available globals: THREE, OrbitControls, EffectComposer, RenderPass, UnrealBloomPass, canvas, width, height."* — entrada `{code, height}`, e **`code` tem `default`** no schema: o próprio schema carrega o template de cena válida |
| `learn_threejs` | entrada vazia; retorna **2.849 caracteres** de Markdown: lista de globals ("`THREE` — Three.js library (**r181**)"), template de fundo transparente, sólido × transparente, cubo girando |
| Stack | 11 dependências: `three ^0.181.0`, `react`/`react-dom ^19.2.0`, `express ^5.1.0`, `cors`, `zod ^4.2.0`, 5 pacotes `@modelcontextprotocol/*@2.0.0`; `engines.node >=20`; 6 arquivos no tarball |
| Instalação recomendada | `npx -y --silent --registry=https://registry.npmjs.org/ @modelcontextprotocol/server-threejs --stdio` — o `--registry` fixo no README oficial aparece **também** como `publishConfig.registry` no `img2threejs`; é o hábito de neutralizar registry espúrio |
| Não está | na lista de servidores de referência (`modelcontextprotocol/servers` — **0** ocorrências de "three" no README) nem na maior lista comunitária (`punkpeye/awesome-mcp-servers` — **0** ocorrências de "three" no README, varredura feita só no README) |

Dois achados de leitura, não de execução: (i) **o contrato do tool é "escreva JavaScript contra 7 globals injetados"** — é um DSL de código com validação zero no servidor, e o que protege o host é o sandbox do iframe do App, não o MCP; (ii) `serverInfo.version` diz `1.0.0` enquanto o pacote é `2.0.4`, e o texto de doc diz `r181` enquanto a biblioteca do repo já está em r187 — o exemplo **congela** a versão que documenta porque o caret em `0.x` não deixa segui-la (§5.3). É o mesmo trade-off que a base discutiu em `LR-FORGE-025`: número dentro da Skill é verificável e é acoplado.

### 8.2 Os outros MCPs de three.js encontrados

| Objeto | O que faz | Sinais medidos |
|---|---|---|
| `DmitriyGolub/threejs-devtools-mcp` ★136 · MIT · npm `threejs-devtools-mcp@0.5.0` (2026-10-14) | "inspect and edit scenes, materials, shaders, lights **in real time** from any AI agent"; topics incluem `react-three-fiber` | criado 2026-03-15, repo 2.138 kB, último push 2026-10-14 — **não executado** |
| `Keeno-Corp/paprika3d` ★8 · Apache-2.0 · npm `paprika3d@0.4.5` (2026-11-23) | "Three.js MCP server **and Claude Code plugin**: screenshot, play, test and profile the three.js pages your coding agent builds" | criado 2026-10-13; `bin: paprika3d → src/cli.js`; homepage com `?ref=npm` — o loop de QA (screenshot/play/profile) é o desenho interessante, não as estrelas |
| `creativedswork/threejs-editor-mcp` ★2 · MIT | "Lightweight Three.js editor delivered as an **MCP App**" | adota o formato `mcp-app` sem o SDK oficial; pequeno o bastante para ler inteiro antes de usar |
| `locchung/three-js-mcp` ★29 · **NOASSERTION** · push 2025-03-23 | "controlling ThreeJs source code, only basic f…" | morto há 20 meses |
| `basementstudio/mcp-three` ★26 · **sem licença** · push 2026-11-01 | — | sem `LICENSE` = não usar (§7 do `governance/LICENSE-AND-PROVENANCE-POLICY.md`) |
| `ThreeNativeHQ/threenative-asset-mcp` · npm `threenative-asset-mcp@0.21.4` (2026-11-27) ★7 | "discovering and **safely downloading** 3D and game assets" | licença **`UNLICENSED`** no registry; versão 0.21.4 com ★7 = o npm publica mais rápido que a adoção |
| `oh-codes/Blender2Threejs-MCP` ★1 · MIT | ponte Blender→three.js | irrelevante perto de `ahujasid/mcp-for-blender` (★36.042), que a base já trata em `cross-project/agents/BLENDER-MCP-DIGEST.md`; a relação útil aqui é o *contrato de saída* (glTF), não o MCP |

### 8.3 Skills de three.js: o que a base já tinha sem saber

O `LR-STUDIO-006` traz `skills/web-engines/threejs-scene-setup/SKILL.md` (247 linhas / 11.469 B), e eu li o arquivo inteiro. Ele ensina, na ordem:

1. **ler a versão instalada primeiro** (`package.json` ou import map) — "an existing project keeps its release unless the user asks to upgrade";
2. resolver `three` e `three/addons/` por bundler ou import map (nada de `r128` no CDN ✓ alinhado com o §1 do `llms.txt` oficial);
3. câmera fora da origem, `devicePixelRatio` **com teto**;
4. **"Prove the pipeline with an unlit mesh first (`MeshNormalMaterial`). Only then switch to lit materials"** — ordem de depuração que economiza o ciclo inteiro;
5. estado do jogo em objetos planos copiados sobre os meshes a cada frame, porque "Meshes then stay a view, and **state can be saved and tested without a GPU**";
6. resize; e por fim `## Verify`: `npm run build`/`tsc --noEmit` com `@types/three` **pareado** à versão do three, e um `smoke.mjs` de Playwright que falha em `pageerror`/console-error, espera `window.renderer.info.render.calls > 0`, extrai `info.render.{calls,triangles}` e `info.memory.geometries`, tira screenshot e **perde e restaura o contexto WebGL** de propósito. Sem automação de navegador: pedir ao usuário e reportar console.

**É a primeira Skill nesta base que descreve um teste de render com contadores em vez de pixels** — e a que melhor se encaixa no `governance/TESTING-PROTOCOL.md`, porque o `renderer.info` é verificável em sandbox sem GPU (o que aqui não roda é o navegador, não o render).

### 8.4 `img2threejs` — a Skill de 22.023 estrelas, auditada por direito próprio

[Delta img2threejs v2.5](../../cross-project/gamedev/RADAR-SKILLS-2026-12-16.md#img2threejs--delta-v25). A medição abaixo permanece no v2.0.1.

`img2threejs/img2threejs` (Apache-2.0, criado 2026-07-15, push 2026-11-25, 45.119 kB; contribuidores `kokorolx` 81 · `hoainho` 38 · `github-actions[bot]` 1). A base o conhecia como cópia vendorizada dentro de `LR-STUDIO-012` e já lhe tinha lido a licença na origem (2026-11-22, `projects/lia-studio/INDEX.md` §5). Aqui ele foi aberto por inteiro e **executado**. Medidas no tag `v2.0.1`:

- `SKILL.md` = **466 linhas · 4.234 palavras · 34.273 B**, com frontmatter `name`, `description` (com gatilhos de uso **e** de não-uso), `license: Apache-2.0` e **`version: 2.0.1` no topo** — a forma exata que o `LR-STUDIO-012` registrou como ausente no vendor (que aninhou `version` em `metadata:` e quebrou dois testes próprios).
- O arquivo se autodefine como **roteador**: *"This file is the always-loaded router: it holds the order of operations and every hard rule as one line. The full contract behind each rule lives in the `grimoire/` or `docs/` file that rule names — read the named file at the moment you reach that stage, not before."* `grimoire/` = 31 `.md` / **36.454 palavras** (≈8,6× o roteador) em 7 grupos (`intake`, `build`, `character`, `feedback`, `readiness`, `review`, `glossary`).
- Pipeline em **8 estágios** nomeados: `blockout → structural → form → material → surface → lighting → interaction → optimization`, "self-correcting until every identity-defining feature clears its threshold"; os portões são scripts Python determinísticos, e o modelo só gasta token em julgamento visual e código.
- `docs/TOKEN_COST.md` abre com a frase que a base repete em todo lugar: *"The numbers below are engineering estimates, not a measured benchmark."* E fecha o orçamento: **~80k–180k tokens por objeto**, sendo 30k–70k o loop de revisão (5–8 ciclos), ~20k–45k escrever o gerador, e **~2k–5k** os scripts determinísticos — com a regra explícita: *"validation, gating, detail counting, sheet packaging, and pipeline state never eat context"*.
- **Zero dependência de terceiros no motor**: `forge/requirements.txt` são 6 linhas dizendo que tudo é stdlib (`json, argparse, struct, zlib, pathlib, math, subprocess`) — PNG e folhas de comparação saem de `struct`/`zlib` na mão, "no Pillow/numpy/OpenCV/Playwright required". Executei: `python3 -m unittest discover -s forge/tests` → **Ran 1.416 tests in 71,13 s · OK (skipped=64)**, exit 0, Python 3.11.2 do sistema, nenhum `pip install`. `npm test` (o instalador) → **20 de 20 passando**, e um dos testes se chama *"local edits in an existing managed release are never overwritten"*.
- `forge/` tem 86 `.py` / 38.610 linhas em 5 estágios + `tests/` (102 arquivos); `docs/` tem 26 `.md` incl. `ARCHITECTURE.md`, `EMISSION_TARGET_SOCKET.md`, `STAGE_R_TEST_PLAN.md`, `RESEARCH_TRELLIS2_TO_IMG2THREEJS.md`.
- **Orçamento de Skill como portão de CI**: `scripts/ci/skill-budget.json` = `{file: "SKILL.md", max_words: 4300, baseline_words: 4102, note: "main count + ~5%. Raise max_words only deliberately, with justification in the PR."}` e `skill_budget.py` compara com `len(read().split())`. Medido: o `SKILL.md` enviado está em **4.234 palavras** — 98,5% do teto, com **66 palavras de folga**, e o `baseline_words` do config está 132 palavras *abaixo* do arquivo real (ninguém atualizou a baseline; o portão é de teto, não de igualdade, então passar é correto — mas o número de referência do repo envelheceu).
- 8 workflows: `ci.yml` chama um **workflow reutilizável do próprio org pinado por SHA** (`uses: img2threejs/ci-workflows/.github/workflows/python-ci.yml@dd3a7730…`, com comentário `# ci-workflows v1.1.0`) e o job `cli` testa em **Node 18 e 22**; há `docs-quality.yml`, `readme-tables-sync.yml`, `pr-issue-close-policy.yml`, `beta-release.yml`, `release.yml`, `cli-publish.yml` e `issue-triage.yml`.
- Instalador anti-deriva: `npx --yes img2threejs@latest install` mantém **um checkout compartilhado** e coloca *symlink* por host (`hermes`, `claude`, `codex`, `opencode`), **recusa (exit 2)** substituir um existente; `doctor` para os dois modos, `img2 update <plugin> --check` com semântica de exit code documentada (*"exits 1 when an update is pending, not only on errors"*), `img2 remove` desarquivando links e **backupeando** o checkout gerenciado. E a honestidade: *"Neither doctor command proves visual likeness or animation quality"*.
- O pacote npm é **só o instalador**: `files: ["bin/img2threejs.mjs"]`, `version: 0.2.0` no `package.json` contra `version: 2.0.1` no `SKILL.md` e tags `v2.0.1` — **dois números de versão independentes** no mesmo repositório (skill e CLI), o que explica por que o `LR-STUDIO-012` viu divergência de badge.
- Detalhe de proveniência: o gráfico de "Star history" no README aponta para **`hoainho/img2threejs`** (o dono antigo) enquanto o repo é a org `img2threejs/` — o link de métricas sobreviveu à mudança de dono. E a URL embute um `sealed_token` público do star-history; não é credencial, mas um `check_secrets` caseiro deveria aprender a distinguir.

### 8.5 Dois apps 3D que tratam agente como usuário primário

| Objeto | Fato medido | Por que registrar |
|---|---|---|
| `pascalorg/editor` ★25.829 · MIT · "Open-source 3D architecture software for AECO, scan-to-BIM. **Agent-friendly, browser-first, MCP, CLI**" | 6.514 arquivos; **235 caminhos** contendo `mcp`; pacote dedicado `packages/mcp` com `CHANGELOG.md`; `mcp.json` **e** `.cursor-plugin/mcp.json` na raiz; `packages/cli/src/mcp-service.ts` + `mcp-service.test.ts` + `test-support/fake-mcp-service.ts`; workflows `mcp-ci.yml`, `mcp-registry.yml` e **`mcp-registry-deprecate-legacy.yml`**; `AGENTS.md` **e** `CLAUDE.md` na raiz **e** por app (`apps/editor/`, `apps/ifc-converter/`); 5 `SKILL.md` — `skills/pascal-3d`, `skills/architect`, `skills/furniture-fit` (uso) e `.agents/skills/open-pr`, `.agents/skills/review-architecture` (contribuição) | É o único objeto da varredura com MCP **publicado no registry com pipeline de deprecação da entrada antiga** e com Skills para *contribuir* além de Skills para *usar*. Se a Lia algum dia expuser o Studio a agentes, esta é a arquitetura de referência a ler, não o MCP de three.js |
| `google/three-live` ★523 · Apache-2.0 · *"On-device JIT compiler turning **live, AI-generated Three.js** into native Android (Filament & Jetpack XR), iOS/visionOS (RealityKit), and WebXR"*, com `> Disclaimer: This is not an officially supported Google product.` | 1.077 arquivos; `.mcp.json` na raiz; **servidor MCP escrito em Rust dentro do compilador** (`compiler/src/mcp.rs`); `skills/three-live-authoring/SKILL.md` + `references/{debugging-and-csp.md, recipes.md, xr-traits-and-plugins.md}` + `skills/xr-live-plugin-dev`; 185 arquivos `.ts` | O three.js virou **língua-alvo**: o que o agente escreve é three.js, e outra coisa compila para nativo. É o argumento mais forte da rodada de que o valor está em cima do three.js, não dentro dele. Nota de ambiguidade de nome exigida pela Etapa A: o `three` de "three-live" é "3D", não a biblioteca; a relação com a biblioteca é de *consumo do dialeto* |

## 9. Quatro padrões que se repetem — e que a base ainda não tem

1. **Documento para agente como artefato gerado e portado.** three.js: `build-llms` + `.gitignore` de artefato + `Protected Folders Check` proibindo edição humana de `build/` e `docs/`. Lia Research hoje tem `catalog/catalog.tsv` gerado e `check_catalog_sync` comparando com o gerador — o mesmo princípio — mas **não tem** o portão "nenhum humano edita o derivado". É um `check_*` de ~10 linhas no `tools/validate.py`.
2. **Orçamento de contexto com ratchet.** `img2threejs`: `max_words 4300` / `baseline_words 4102` em arquivo, "raise only deliberately, with justification in the PR". A base tem `check_sizes` em *bytes de documento* (aviso acima de 250 KB) e nenhum teto em *palavras carregadas por agente* sobre os seus próprios `SKILL.md` de `projects/lia-agent-hub/skills/`.
3. **Portão negativo de render por contador.** O `threejs-scene-setup` espera `renderer.info.render.calls > 0` e testa perda de contexto WebGL; o `motion-qa` do `LR-FORGE-025` tem fixture negativa que "must FAIL". Nenhum dos dois está no `governance/TESTING-PROTOCOL.md` — a categoria "teste que só prova que o pipeline acordou" precisa de nome e de nível próprio.
4. **Custo declarado como projeto.** `docs/TOKEN_COST.md` com a frase "not a measured benchmark", por estágio, com o dominant cost nomeado. A base mede segundos e bytes (test-log, `E19` do `LR-FORGE-025`), **nunca token por operação de agente** — e é o número que decide se um pipeline assim é viável na Lia, que roda em sandbox sem GPU.

## 10. O que sugiro considerar por app (sugestão, não instrução)

- **Lia Studio.** A pergunta de viabilidade não é "usar three.js" (MIT, zero dependências, reproduzível byte a byte — difícil de objetar por esse lado), é **qual piso de bundle** se aceita embutir: ~124 KB gzip para um hello-world WebGL medido (§4), e `@pixiv/three-vrm` já é o caminho que `LR-UI-006` e `LR-FORGE-024` documentaram para avatar. O `manual/` tem 60 páginas e o `llms-full.txt` 379 KB — levar o corpus **para dentro** do repo da Lia é redistribuição de docs (MIT permite, mas exige a licença junto; `examples/fonts/*` **não vem** no pacote npm, §4).
- **Lia Forge.** `three/addons/exporters/*` (8 arquivos em `examples/jsm/exporters/`) e `generators/*` (16) são a borda de export; a decisão de contrato que importa é a do `img2threejs` sobre *targets*: "um `--target <kind>` é uma transformação terminal do modelo já construído, verificada até o limite declarado, nunca um segundo caminho de construção" (§8.4).
- **Lia Agent Hub.** Dois registros concretos para as `DR-0011`/`DR-0012` (`PENDING`, Data 2026-11-17): (i) `pascalorg/editor` publica **e depreca** entradas no registry MCP por workflow; (ii) `img2threejs install` **recusa exit 2** sobre instalação existente e `img2 remove` faz backup — política de instalação é script testável, não prosa (`npm test`: 20 testes). Para o manifesto de `LR-AGENT-009`, o `img2threejs` é o caso real do padrão "Skill aponta, documento manda" com **teto de palavras** — §9.2.

## 11. Relações com o que a base já sabe (mão dupla)

| Vínculo | O que esta rodada acrescenta ao outro lado |
|---|---|
| `LR-STUDIO-012` (`mr-mak-workspace`) | seu `img2threejs` vendorizado tem upstream auditado aqui (§8.4): 1.416 × OK no tag `v2.0.1` contra 1.418 / 2 falhas / 64 skipped no vendor — os 64 skipped batem, e as 2 falhas são exatamente os dois testes de frontmatter/badge do vendor |
| `LR-STUDIO-006` (gamedev skills) | `skills/web-engines/` tem 7 entradas = **6 Skills** + README, e **3** das Skills são de three.js em r187; li `threejs-scene-setup` por dentro e ele cumpre o padrão de versão pinada que o §3 do dossiê afirma |
| `LR-UI-006` (Animama) | `three ^0.182.0` = jaula `0.182.x` (§5.3); e o `@pixiv/three-vrm-materials-mtoon` já está em 3.6.0 (2026-11-24) enquanto o pin do Animama é `^3.5.5` |
| `LR-FORGE-025` (still2rig-psd) | os dois polos de Skill que o §13 do dossiê discute agora têm um contra-exemplo declarado: `img2threejs` proíbe o roteador de duplicar o contrato **e** orça o roteador em palavras; `still2rig` coloca os números dentro da Skill |
| `LR-AGENT-009` (manifesto de Skill/workflow) | `UPSTREAM.md` "obrigatório se de terceiro" tem aqui o caso positivo (`img2threejs` mantém CHANGELOG + badge de versão + `LICENSE` Apache no diretório da Skill) e o negativo (o `threejs-devtools-mcp` não registra upstream do `three` que embute) |
| `LR-CMP-004` (gates de Skill) | entra um quarto gate no comparativo: `skill_budget.py` (+ `link-baseline.txt` de ratchet para links) — ver `docs-quality.yml` do mesmo repo |
| `LR-MCP-002` (panorama MCP) e `LR-AGENT-006` (Skills/MCP vistos pelo Studio) | o **MCP Apps** (`ui://…` com `mimeType: text/html;profile=mcp-app`) é a peça que o panorama não tinha: um resource de UI, não um tool de texto; o exemplo de three.js é o artefato oficial mais próximo de um "viewer de Lia exposto a agente" |
| `LR-SEC-008` (squatter de Blender MCP) | dois candidatos aqui têm licença ausente (`basementstudio/mcp-three`) ou `UNLICENSED` (`threenative-asset-mcp`) com ★7 e 0.21.4 — o padrão "npm publica antes de haver adoção" é o mesmo vetor |
| `LR-VEC-001` (PerfectVector) e `LR-FORGE-021` (HairDeck) | referência só de contraste de método: nenhum dos dois objetos tem doc derivada nem portão de reprodutibilidade; three.js tem, e por workflow |

## 12. Tentativas (Etapa D — tudo que foi feito, inclusive o que não virou fato)

| # | Tentativa | Resultado |
|---|---|---|
| T1 | baixar `codeload…/tar.gz/refs/tags/r187` | OK — 374.823.589 B, 578 MB extraídos, 6.471 entradas |
| T2 | `npm install --ignore-scripts` | OK — 179 pacotes, sem rede fora da allowlist; sem a flag o postinstall do Puppeteer quebra |
| T3 | `npm run build` + `cmp` contra `build/` versionado | OK — 6,85 s, **6/6 idênticos** |
| T4 | `node utils/llms/build.js` + `cmp`/`diff -rq` contra `llms*.txt` e os 836 `.md` | OK — 3,22 s, **tudo idêntico**, 0 arquivos divergentes |
| T5 | `npm run lint-core` | OK — limpo em 12,56 s |
| T6 | `npm run test-treeshake` | OK — 5 bundles medidos (§4) |
| T7 | smoke Node no bundle | OK — 443 exports, `toJSON` 2.184 B, `WebGPURenderer` ausente em `three` (medido, não presumido) |
| T8 | `npm run test-unit` | **BLOCKED** — Puppeteer sem Chromium (`puppeteer.unit.js:85`); nenhum pixel verificado |
| T9 | `npm install @modelcontextprotocol/server-threejs` + handshake stdio | OK — 2 tools, 1 resource, `learn_threejs` = 2.849 caracteres; `three` resolveu **0.181.2** |
| T10 | `img2threejs@v2.0.1`: `npm test` e `python3 -m unittest discover -s forge/tests` | OK — 20/20 e **1.416/1.416 (64 skipped) em 71,13 s**, sem dependências |
| T11 | medir downloads do `three` no npm | **não feito** — `api.npmjs.org` não está na allowlist do sandbox (o badge do README aponta para npmtrends); `NOT_RUN`, não `BLOCKED`: dá para fazer noutra máquina |
| T12 | rodar `test-e2e-cov` | **não feito** — exige os 621 exemplos servidos + navegador; mesmo motivo do T8 |
| T13 | varrer `examples/**` quanto a assets de terceiros | **parcial** — só os arquivos de licença encontrados por nome (`find -iname '*license*'`); não houve leitura caso a caso dos modelos/texturas |
| T14 | `gh api search/repositories` com `in:name,description,readme` | **ruído inútil** — as 12 primeiras posições saem de three.js (projetos gigantes que citam a palavra); a varredura útil veio de `in:name`, `topic:threejs topic:mcp` e do search do registry npm |
| T15 | confirmar `docs/inventory/coverage-matrix.tsv` como destino de propagação | **inexistente** na base (só `license-matrix.tsv` existe); declarado inexistente, não "corrigido" |

## 13. Evidências

| # | Afirmação | Rótulo | Base |
|---|---|---|---|
| E1 | `LICENSE` é MIT (`Copyright © 2010-2026 three.js authors`, 21 linhas), sem `NOTICE` na raiz | **CONFIRMED** | arquivo no snapshot `r187` |
| E2 | zero dependências de execução; 17 dev; `engines` ausente; `allowScripts` para puppeteer/fsevents | **CONFIRMED** | `package.json` lido |
| E3 | `llms.txt` de raiz (274 B) + `docs/llms.txt` (5.404 B/159 l.) + `docs/llms-full.txt` (378.970 B/8.596 l.) **versionados** | **CONFIRMED** | `stat`/`wc` no snapshot |
| E4 | a superfície de doc para agente é **reproduzível**: 3/3 arquivos e 836/836 páginas `.md` byte-idênticos após `node utils/llms/build.js` | **MEASURED** | T4; `cmp` + `diff -rq` = 0 linhas |
| E5 | o bundle publicado é reproduzível: 6/6 `build/*` byte-idênticos após `npm run build` (6,85 s) | **MEASURED** | T3 |
| E6 | edição humana de `build/`/`docs/` é **bloqueada por workflow** para não-maintainers | **CONFIRMED** | `.github/workflows/protected-folders.yml` lido |
| E7 | superfície real: 443 exports em `three`, 637 em `three/webgpu`, 819 em `three/tsl`; `WebGPURenderer` indefinido no entry WebGL | **MEASURED** | T7/T2 (`Object.keys(module).length`) |
| E8 | piso de bundle de um hello-world: 520.080 B min / **124.494 B gzip** (WebGL) e 793.188 / 211.543 (WebGPU); full min 783.569 / 1.119.102 | **MEASURED** | `npm run test-treeshake` + `gzip -9` |
| E9 | o pacote npm **não** contém `examples/fonts/` nem `docs/` embora `exports` anuncie `./examples/fonts/*` | **MEASURED** | `tar -tzf three-0.187.0.tgz` (1.277 entradas, 0 hits) |
| E10 | 621 exemplos registrados × 622 `.html`, diferença = `index.html`; categorias com **webgpu 243 > webgl 221** | **MEASURED** | `examples/files.json` parseado |
| E11 | 17 `@deprecated since rNNN` no `src/` (16 com substituto nomeado), r181…r187; **nenhum texto de política** em README/CONTRIBUTING/docs | **MEASURED** | `grep` contado; ausência por `grep -i deprecat` = 0 |
| E12 | 119.572★ · 37.057 forks · 2.523 watchers · 402 issues · 48.717 commits · 2.638 contribuidores · criado 2010-03-23 · push 2026-11-27 | **CONFIRMED** | `gh api` em 2026-11-28 (contagens de API, não de scrape) |
| E13 | r187 = `7e89746a…` (2026-10-30T07:56:52Z); `dev` está **285 commits à frente** | **CONFIRMED** | `commits/r187`, `compare/r187...dev` |
| E14 | 315 versões npm desde 0.54.0 (2012-12-07); `0.185.1` e `0.186.1` são hotfixes de release | **CONFIRMED** | `npm view three versions time` |
| E15 | o servidor MCP oficial de three.js expõe **2 tools** (`show_threejs_scene` com `{code,height}` e `default` no schema; `learn_threejs` sem entrada, 2.849 caracteres), **1 resource** `ui://threejs/mcp-app.html`, 0 prompts, `serverInfo.version` 1.0.0 × pacote 2.0.4 | **MEASURED** | T9, `tools/list` + `tools/call` em stdio |
| E16 | `img2threejs` v2.0.1: **1.416 testes OK, 64 skipped, 71,13 s** sem instalar nada; instalador 20/20; `SKILL.md` 466 l./4.234 palavras; budget 4.300 com baseline declarada 4.102 | **MEASURED** | T10 + `wc` no snapshot do tag |
| E17 | `img2threejs` tem 8 estágios, `grimoire/` com 31 `.md`/36.454 palavras, `TOKEN_COST` ~80k–180k tokens por objeto com disclaimer de estimativa | **CONFIRMED** | README/`docs/` lidos no snapshot |
| E18 | `threejs-scene-setup` (do objeto já auditado `LR-STUDIO-006`) usa import map, `three/addons/`, `MeshNormalMaterial` primeiro e verificação por `renderer.info` + perda de contexto WebGL | **CONFIRMED** | arquivo lido via API (247 linhas) |
| E19 | `pascalorg/editor` = 235 caminhos `mcp`, `mcp.json` + `.cursor-plugin/mcp.json`, `packages/mcp`, `mcp-registry-deprecate-legacy.yml`, `AGENTS.md`/`CLAUDE.md` por app, 5 `SKILL.md` | **CONFIRMED** | `git/trees?recursive=1` (6.514 paths) |
| E20 | `google/three-live` compila **three.js gerado por agente** para Filament/RealityKit/WebXR; tem `.mcp.json`, `compiler/src/mcp.rs` e 2 skills com `references/`; não é produto oficialmente suportado pelo Google (disclaimer lido) | **CONFIRMED** | README + árvore por API |
| E21 | nenhuma lista grande de MCP traz servidor de three.js: `modelcontextprotocol/servers` README 0 ocorrências; `punkpeye/awesome-mcp-servers` README 0 ocorrências | **MEASURED** | `grep -i` nos READMEs baixados |
| E22 | `three-devtools`/`paprika3d`/`threejs-editor-mcp`/`mcp-three`/`threenative-asset-mcp`: ★, data de push, licença e versão **confirmados por API/registry**; **nenhum foi executado** | **CONFIRMED** (metadado) / sem rótulo de execução | `gh api repos/…`, `npm view` |
| E23 | `@pixiv/three-vrm-materials-mtoon` está em 3.6.0 (2026-11-24) e `troika-three-text`/`-utils` em 0.54.0 (2026-11-25) — o ecossistema de addons se move mais rápido que os pins documentados nos dossiês da base | **CONFIRMED** | `npm search` no registry (não é número de downloads) |
| E24 | `three@0.187.0` é `latest`; não há dist-tag `next`/`beta` | **CONFIRMED** | `npm view three dist-tags` |

## 14. O que não verifiquei, e por quê

1. **Render.** Nenhum pixel foi visto: `test-unit`, `test-unit-addons`, `test-e2e`, `test-e2e-webgpu` e `make-screenshot` exigem Chromium via Puppeteer, e o binário não é alcançável deste sandbox (a tentativa T8 falha em `resolveExecutablePath`). Toda afirmação sobre "a imagem sai certa" é, daqui, `BLOCKED` — inclusive sobre os 621 exemplos.
2. **Downloads/popularidade real.** Sem `api.npmjs.org` na allowlist, não medí taxa de download; o `?ref=npm` na homepage do `paprika3d` e os badges de npmtrends/jsDelivr do three.js são **afirmação de terceiro** (`REPORTED`) e não foram convertidos em número aqui (T11 = `NOT_RUN`).
3. **`ext-apps` sob licença NOASSERTION.** A API não resolveu um SPDX; o texto que rege os exemplos (inclusive o servidor de three.js) **não foi lido linha a linha** — é `MIT` no `package.json` do pacote publicado, o que é diferente de MIT no repositório-pai. Antes de qualquer uso em produto, reler o `LICENSE` do `modelcontextprotocol/ext-apps` no commit.
4. **Assets de `examples/`.** T13 é parcial: só encontrei arquivos de licença por nome. Texturas, modelos (`.glb`, `.fbx`), fontes (`examples/fonts/` com `LICENSE` e `droid/NOTICE` próprios) e os `.json` de typeface **não** foram auditados um a um. Se a Lia copiar um exemplo em vez de importar a biblioteca, esta é a auditoria que falta.
5. **Os 7 MCPs de §8.2 não rodaram** (e os 2 apps de §8.5 também não). Metadado ≠ comportamento; `threejs-devtools-mcp` (★136) é o próximo a executar, porque "editar cena em tempo real" implica um canal de escrita no runtime do app — e é daí que vem risco real, não do `learn_threejs`.
6. **`img2threejs`: a rota Colab/GPU e o `--target` de exportação não foram exercitados**; rodei testes do repo (1.416 + 20) e li o contrato, mas **nenhuma reconstrução de imagem real** foi feita — o que exige um agente com visão no loop e o custo de ~80k–180k tokens declarado por eles.
7. **A contagem `def test_` (1.453) não bate com a executada (1.416).** Não investiguei a causa (helpers paramétricos vs. coleta do `unittest`); registro a discrepância em vez de escolher um dos números.
8. **A revisão de segurança da dependência não foi feita além do óbvio:** `npm audit` não foi rodando no snapshot (o lockfile é do projeto, não nosso) e 0 advisories publicados no GitHub não significa 0 CVE — significa nenhum *advisory* no banco do repo. `tools/check_upstream.py` cobre pins desta base, não upstreams de terceiro.

**O que mudaria a conclusão:** (i) qualquer falha de render em `test-e2e` ao rodar numa máquina com navegador; (ii) descobrir que o `docs/pages/*.html.md` **não** é publicado em `threejs.org` (aí o corpus de Markdown seria só um subproduto interno e a recomendação de §9.1 perderia força); (iii) um `threejs-devtools-mcp` que expose escrita de cena **sem** autenticação local ao ser executado — isso moveria o objeto de §8.2 de `não executado` para a pauta do `LR-SEC-*`; (iv) o `baseline_words` do `img2threejs` ser atualizado com teste, o que fecharia o §8.4 como "ratchet mantido" em vez de "ratchet com referência velha".
