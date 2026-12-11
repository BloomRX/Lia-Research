# DR-0025 — Motor de produção próprio e independente como direção do Lia Forge (determinação do proprietário)

| Campo | Valor |
|---|---|
| ID | DR-0025 |
| Estado | **ACCEPTED** (determinação do proprietário, 2026-11-29) |
| Decisor | proprietário BloomRX |
| Data da decisão | 2026-11-29 (mensagem: "Registre o motor próprio e independente como direção de produto já aprovada. A escolha definitiva da stack, das bibliotecas e do primeiro piloto permanece pendente de decisão do proprietário.") |
| Alcance | **GOVERNANÇA** — define o que o Research pode recomendar e como registrar a direção; **não** aprova stack, biblioteca, piloto, adoção nem implementação em nenhum app. Decisão de adoção e implementação vivem no repositório do projeto (`decisions/README.md` §2 e §4) |
| Número | **`DR-0025`.** A numeração segue `DR-0024`; `DR-0020`–`DR-0023` continuam reservados por referência sem arquivo (`RESEARCH-INDEX.md` §4-bis) e a fila para reconciliar os ids é o item **36** de `RESEARCH-BACKLOG.md` §5 |
| Base factual | `cross-project/forge-engine/FORGE-ENGINE-DIGEST.md` (`LR-FORGE-051`) com seus 47 arquivos, incluindo as três provas reproduzíveis e o mapa de capacidades · `repositories/open-3d-skills/REPORT.md` (`LR-FORGE-050`) · as 14 capacidades de `cross-project/character-creation/FORGE-FUNCTIONAL-CONSOLIDATION.md` (`LR-FORGE-048`) · as 22 vias A–H de `cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md` (`LR-LIC-007`) |
| Onde é aplicado | `MISSION.md` §4 (o que o Research encaminha) · `governance/RESEARCH-GOVERNANCE.md` §6.1 (a diretriz de consolidação) e §7 · `projects/lia-forge/INDEX.md` · `RESEARCH-ROADMAP.md` (piloto e gate Windows) |
| Reversível? | sim — é direção, não código; reverter não invalida medição, dossiê, prova nem evidência já registrados |

---

## 1. O que o proprietário determinou

1. **A direção está aprovada:** o Lia Forge evolui para ter **motor de produção próprio e independente**. A prova
   de independência adotada pelo estudo é criar, editar, validar e empacotar uma produção completa **sem** Blender,
   Krita, ComfyUI, serviços pagos ou Agent Hub instalados; interoperabilidade continua por arquivos ou adaptadores
   opcionais.
2. **Não está aprovado — e continua pendente do proprietário:** a escolha definitiva da **stack**, das
   **bibliotecas** e do **primeiro piloto**. Esta DR não seleciona TypeScript, Rust, C++, WebGPU nem Python; não
   escolhe manifold, xatlas, wgpu, Rapier, Jolt, Ozz, MaterialX ou resvg; e não autoriza nenhum pacote no instalador.
3. **O que muda para o Research:** a pergunta "o Forge deve ter núcleo próprio ou continuar dependente de ferramentas
   externas?" **deixa de ser aberta** — recomendações que a reabram como questão em abstrato estão fora de escopo.
   Passam a ser o objeto da pesquisa as perguntas medidas: paridade por capacidade, custo da fronteira de execução,
   direitos e distribuição de cada componente, e desempenho nos perfis-alvo.
4. **O que não muda:** a `DR-0024` continua valendo por inteiro — família funcional antes de módulo, as 5 perguntas do
   princípio de adoção, zero módulo novo por coincidência de nome, jogos como consumidores e ambientes de validação.
   "Motor próprio" **não** é licença para criar um app, serviço ou repositório novo: é o núcleo do Forge existente.

## 2. Por que isto é governança, e não autorização de produto

A base separa quatro camadas — recomendação, direitos verificados, homologação técnica e decisão de adoção — e o
validador exige que todo `DR-*` declare alcance de governança, nunca de adoção (`decisions/README.md` §3). Esta
entrada registra **uma determinação do dono sobre a direção do produto** e o efeito dela no método do Research. Ela
não move nada para `ACCEPTED` como implementação: as cinco alternativas de stack continuam no painel de decisão de
`PLANO-E-DECISOES.md` como hipóteses com gates, exatamente para que a escolha não seja feita por esta base.

## 3. Consequências medidas, não prometidas

| Afirmação | Estado na base em 2026-11-29 |
|---|---|
| Existe prova reproduzível de produção independente | **sim, em escopo sintético**: `experiments/integrated` gera 4 variantes de uma receita (104 · 72 · 104 · 392 triângulos), com GLB, atlas, poster, SFX e timeline; o verificador registrou zero erros e zero avisos do validador Khronos em 4/4 GLBs e leu os modelos em Three.js r187 |
| A prova roda fora da máquina de origem | **confirmado nesta revisão**: reexecutado em outro kernel (Linux 6.1.158 vs 6.18.57), outra glibc (2.36 vs 2.41) e outro Python (3.11.2 vs 3.12.14), com **5/5 artefatos byte a byte idênticos** em 4/4 variantes |
| Geometria booleana e UV têm evidência quantitativa | **sim, em uma máquina só**: 7 casos analíticos com volume esperado igual ao medido, 2 entradas inválidas rejeitadas (`Error.NotManifold`, `Error.NonFiniteVertex`), atlas com **9 charts** e **69,66%** de ocupação; não reproduzido nesta sandbox — o ambiente do estudo está pinado em wheels cp312 (`requirements-linux-cp312.txt`) |
| Física e áudio compartilham o mesmo evento | **sim**: contato no tick 148.000 de uma timeline de 240.000 ticks/s, `event_sample_index = 29.600` a 48 kHz, e os dois solvers rígidos (Rapier 0.21.0, Jolt 1.1.2 em WASM) concordando no passo 61; escopo declarado "synthetic CPU only" |
| Hardware-alvo medido | **não**. Windows 11 x64 / Ryzen 5 5500 / RX 580 2048SP / 16 GB segue sem medição; o protocolo está em `docs/WINDOWS.md` e é gate do piloto, não desta DR |
| Aceite artístico | **não**. A edição autoral da prova foi numérica, sem sessão de desenho manual; avaliação humana continua obrigatória |
| Terceiro componente necessário | **nenhum para a prova**: os scripts da prova integrada usam só a biblioteca padrão, `apiCalls = 0` e `externalApplicationCalls = 0` — verificados na reexecução |

## 4. O que fica pendente do proprietário

| Item | Estado | Quem decide |
|---|---|---|
| Stack (A TS+workers · B Rust · C C++20 · D TS/WebGPU · E Python) | **em aberto**; o estudo propõe A como referência de integração e B/C como backends comparáveis, com gate de paridade por capacidade | proprietário, depois do baseline M0 e da medição em Windows |
| Bibliotecas incorporadas (booleana, UV, otimização, codecs, solver, cor) | **em aberto**; cada uma entra com versão, plataforma, SBOM e direitos próprios | proprietário com a revisão de distribuição |
| Primeiro piloto | **em aberto**; o estudo propõe o farol cinético (Kit Sinalizador) e o painel lista as alternativas | proprietário |
| Baseline M0 no produto real | **não iniciado por esta base** — exige acesso de leitura ao estado atual do Forge | dono do produto / Codex Principal |
| Homologação Windows | **não executada** | proprietário, com o protocolo do `docs/WINDOWS.md` |

## 5. Limites desta determinação

Não autoriza: criar repositório, app, serviço ou interface novo; alterar qualquer produto; distribuir dependência;
habilitar add-on de terceiros; comprar licença; publicar material de terceiro. Registra: a direção do Forge Engine,
o direito do Research de tratá-la como encerrada em abstrato, e a obrigação de manter stack, bibliotecas e piloto
como decisões do dono. A matriz `data/inventory/internal-consolidation-map-2026-11-29.tsv` não muda — suas 47 linhas
continuam com `novo_modulo_recomendado = NÃO` — porque motor próprio **não é módulo novo**: é o núcleo do produto que
já existe.
