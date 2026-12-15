# Radar de referências de rigging 2D — PixelHachi e o círculo próximo

| Campo | Valor |
|---|---|
| ID | `LR-STUDIO-014` |
| Categoria | character-creation (referência externa observável; ferramenta e método de QA) |
| Projetos | Lia Forge 2.0, Lia Studio, Lia Agent Hub · **sem efeito sobre Lia Project / Lia Model Lab** |
| Autoria | **Produzido pelo agente Arena (Arena.ai), branch `arena/7cf9c65e-lia-research`, sessão de 2026-12-15** — a pedido do dono, que forneceu os links e as prioridades |
| Rodada | Complemento à pesquisa de personagem; **não abre missão independente** (`MISSION.md` intocado) |
| Fontes | 10 URLs de `x.com` fornecidos pelo dono, lidos via página pública e via `cdn.syndication.twimg.com/tweet-result` (endpoint público de incorporação); contagem de objetos da base lida em `ae50e9f` |
| Data | 2026-12-15 · próxima revisão 2027-01-15 |
| Estado da pesquisa | **RESEARCHED** — observação de referências artísticas; nada foi executado contra produto |
| Execução | **NÃO EXECUTADO** — nenhum vídeo foi assistido, baixado ou medido; nenhuma ferramenta foi construída |
| Natureza | triagem de referências. Não autoriza incorporar ilustrações, personagens, modelos, vídeos ou capturas de terceiros |

---

## 0. Como ler esta ficha

Vale a régua da casa: **pesquisa → prova sintética → implementação real → homologação → decisão de
adoção**. Este documento está inteiro no primeiro degrau. Observar o trabalho de um rigger é
`RESEARCHED`; não é homologação de produto nem adoção de tecnologia, e não move o estado de nenhum
objeto do catálogo. O que aqui aparece como "critério testável" é **proposta de teste**, não teste
executado.

Nenhuma mídia foi transferida para o repositório: nem vídeo, nem quadro, nem captura de tela, nem
URL de CDN de terceiros. A ficha guarda identificação pública (autor, data, métricas) e trechos
curtos de texto, citados com crédito.

## 1. O que o dono pediu e o que os links entregam

O pedido descrevia os links como tutoriais, demonstrações de editor, técnicas de deformação,
hierarquia de camadas, física secundária, rigging modular e reuso de templates. **A leitura não
confirma essa descrição.** Dos 6 posts indicados, 5 estão abertos: nenhum é tutorial e nenhum
mostra o interior de um editor. O que existe é um post **curatorial** (o autor conta que estuda o
rigging de outros), uma **busca de atribuição** (ele não sabe quem rigou o clipe que admirou),
**duas vitrines comerciais** de YCH e **uma declaração sobre prova de autoria**.

Essa divergência é o resultado mais útil da triagem: quem vende avatar animado publica o
*resultado*, não o *processo*. Radar de referência artística serve para medir **demanda e padrão de
qualidade**, não para aprender técnica. Para técnica, a base já tem melhor fonte (§5).

## 2. O que foi observado

| URL (abreviada) | Data UTC | Interação | Conteúdo (traduzido, citado com crédito) | O que prova | O que **não** prova |
|---|---|---|---|---|---|
| `…/2132445499546312904` | 2026-12-14 12:00 | 11.498 curtidas · 465 reposts · 197 respostas | Prévia animada: *"me diverti demais animando os seios e as coxas. Vou desenhar as roupas a seguir!"* + YCH: *"escolho 1 pessoa para desenhar em 48 horas"* | Demanda de mercado por física secundária em movimento amortecido; ritmo de produção de **48 h** por encomenda | Como o rig foi feito; quais deformadores/física; se a arte é do autor ou contratada |
| `…/2132163389598343406` | 2026-12-13 17:19 | 1.330 · 74 · 6 | *"Fiquei um tempo assistindo e estudando rigging de vtuber divino e elástico para usar como referência. Obrigado, riggers"* · **2 vídeos anexos** | O autor se declara **espectador** de rigging alheio, não instrutor | Qualquer técnica: os dois clipes são resultado, não processo |
| `…/2132163531558793280` | 2026-12-13 17:19:34 | 11 curtidas · 2 respostas | Resposta própria na thread: *"não acho o rigger da demonstração de física dos seios porque salvei há meses, mas o segundo é de @Apple_Teaspoon; se alguém conhecer o primeiro, me avisem"* | **A cadeia de atribuição de referência é frágil mesmo entre gente honesta**; o 2º clipe é creditado a Apple_Teaspoon | A identidade do rigger do 1º clipe (o mais admirado) |
| `…/2131904844676169754` | 2026-12-13 00:11 | 391 · 8 · 9 | *"Será que é tarde para fazer minha versão de YCH disso? 5 frames, 2 opções de tamanho de peito?"* | **Variação como grade parametrizada**: 5 poses × 2 opções = o análogo artístico de um perfil de rig | Que exista um rig reutilizável por trás — pode ser redesenho |
| `…/2131917883328635000` | 2026-12-13 01:03 | 26 · 0 · 6 | *"A esse ritmo, começo a achar que a única prova sólida que artistas podem dar é uma gravação de handcam desenhando direto no dispositivo"* | O problema da **prova de autoria é reconhecido pelo próprio meio** — e é o item mais acionável deste radar (§6) | Nada sobre método de rigging |
| `…/2132128606457659764` | **NÃO RESOLVIDO** | — | — | — | **Tudo.** O endpoint público devolve túmulo; a página, erro. A premissa do pedido ("estrutura de camadas no editor") **não foi verificada** |

Achado colateral, recuperado da própria thread: `…/2132083116927750278` (2026-12-13 12:00,
7.721 curtidas · 272 reposts · vídeo de 2,602 s, 1112×950) — *"não animo com frequência, mas estou
orgulhoso disso"*. É a peça que faltava: o autor **não se considera animador**; a vitrine é de
ilustrador experimentando movimento. Calibra a expectativa sobre o quanto a "qualidade artística"
dos links representa estado da arte de rigging.

**Deriva de métricas:** a mesma thread mostrou 1.330 e 1.332 curtidas para o post de 17:19 em duas
chamadas com minutos de diferença. Números de engajamento aqui são **instantâneos**, não medidas.

### 2.1 Metadados estruturais dos dois clipes de referência

O endpoint de incorporação devolve, junto do texto, a ficha técnica da mídia. Isso é observável
sem baixar nada, e é o único dado relevante para o §6:

- **Clipe 1:** fonte 2328×1688, proporção 291:211 (1,379), 10.261 ms, escada de bits de 256 kbps a
  25,1 Mbps.
- **Clipe 2:** fonte 1080×1080, quadrado, 8.255 ms, até 8,77 Mbps.

Uma resolução de origem **não padrão e não quadrada** (2328×1688) é incompatível com a maioria dos
canvas de exportação de animação e compatível com **recorte de região de tela**. Isso é um
*indício*, não um veredicto: também pode ser recorte manual de um vídeo alheio. Como o autor declara
ter *salvado* os dois clipes de terceiros, a hipótese que importa para a casa é outra — **re-upload
de demonstração de outro rigger**, o que tornaria o material inutilizável como referência com
licença clara, independentemente da resolução.

## 3. Perfis e o que cada um pode render

| Perfil | Conta criada | Seguidores | Autodescrição | Valor para a casa |
|---|---|---|---|---|
| **PixelHachi** | 2021-07-20 | 6.372 | Artista digital; VTubers e YCH sazonal; marcas `#SeafoamAtelier` / `#SeafoamPixels` | Fonte de **padrão de aceitação do cliente** e de ritmo comercial. Não é fonte de técnica |
| **Apple_Teaspoon** | 2022-08-20 | 1.412 | Rigger Live2D, assets para Vtuber, encomendas abertas; ligada a um projeto próprio (HNZK) | **O rigger de verdade deste conjunto** — o clipe creditado a ele é o que a comunidade admira. Vale triagem de portfólio |
| **meiuwun** | 2021-03-12 | 4.159 | Animator & rigger Live2D, **EN/PT-BR** | A única ponte de idioma da lista. Se houver tutorial em português, passa por aqui |
| **toyxyz3** | 2021… 2017-10-27 | 35.416 | Artista 2,5D; publica também em YouTube e Pixiv | Maior alcance e canal de vídeo: **o mais provável de ter método documentado** |

Nenhum dos quatro é fornecedor de software. Nenhum tem licença que cubra arte, personagem ou modelo
— a licença de uma ferramenta aberta não contamina a arte feita com ela (`DR-0024`, separação
código × ativos, vale aqui na mesma forma).

## 4. Vocabulário alinhado à base

O pedido usou dois nomes que não existem neste repositório. Registrados aqui para que a busca futura
não se perca:

| Nome no pedido | O que é nesta base | O que é no mundo |
|---|---|---|
| **"Lia Avatar"** | **Não é projeto** nesta base: `projects/` tem agent-hub, design-foundation, forge, model-lab, project, studio. As âncoras reais mais próximas são **`LR-FORGE-047`** (`repositories/avatar-creator-blender/REPORT.md`, Avatar Creator / AVC Wrap — **3D/Blender**, não rig 2D), **`LR-FORGE-024`** (conversor local de avatar) e o contrato de condução de avatar por agente em `audits/TRANSFER-PACKAGE-2026-12-11.md` §3 | — |
| **"NoLang"** | **Zero ocorrências** em `*.md` e `*.tsv`. Vizinhos reais: `LR-FORGE-009` (autoria de movimento Live2D só com JSON, padrão gerador + validador + verificação), `LR-FORGE-025` (`still2rig-psd`: imagem estática → PSD em camadas com contrato de QA) e a síntese `LR-STUDIO-007` | `no-lang.com`: plataforma de avatar Live2D cuja spec v2.0 (lida em 2026-12-15) mapeia **20 tags de emoção** e **15 de gesto** para `Expressions`/`Motions` via `.model3.json` — convenção de nome `NOLANG_E_<emoção>_<nome>` |
| **"Lia Forge"** | Existe: `projects/lia-forge/INDEX.md`; o gate de rig de avatar nativo `check-native-avatar-rig.mjs` (27.901 B) e `rig_profiles` já são a casa natural dos critérios do §5 | — |

## 5. Cruzamento: a casa já tem a técnica; o radar só traz a régua

A prateleira de física secundária e rig 2D do repositório é maior do que o pedido supunha. Comparar
os links com ela é o que evita retrabalho:

| Capacidade que o radar admirou | O que a base já tem | Estado | O que o radar acrescenta |
|---|---|---|---|
| Física secundária amortecida (cabelo, peito, coxa) | `LR-FORGE-042` `wiggle-2`, `LR-FORGE-044` `jiggle-physics`, `LR-FORGE-030` `squishyfx`, `LR-FORGE-035` `jiggle-maker`, `LR-FORGE-038` `goo-physics` | DOCUMENTED, recomendação ADAPT; licenças GPL exigem separação de código × ativo | **Nenhuma capacidade.** Acrescenta o padrão de resultado que o cliente espera (amplitude alta, sem trepidação) |
| Camadas PSD → rig | `LR-FORGE-025` `still2rig-psd` (**TESTED**), `LR-FORGE-020` `charakuru`, `LR-FORGE-024` `animama-avatar-converter` | ADAPT / REFERENCE_ONLY | Nada de técnica; a vitrine só confirma que hierarquia de camadas é pré-requisito |
| Live2D Cubism: malha, deformadores, parâmetros, física | `LR-FORGE-053` `langcore-live2d-studio`, `LR-FORGE-054` `langcore-vts-kit` | DOCUMENTED | Nada |
| Contratos de avatar 3D/VRM | `LR-FORGE-047` Avatar Creator / AVC Wrap, gate `check-native-avatar-rig.mjs` | REFERENCE_ONLY | Nada |

**Conclusão honesta:** os links não revelam nenhuma técnica que a base já não tenha catalogado. O
valor do radar está inteiramente no §5.1 — critérios de qualidade — e no §6 — prova de autoria.

### 5.1 Critérios artísticos convertíveis em teste e em ferramenta de autoria

Cada linha parte de um sinal observado, vira critério, e propõe um verificador. **Nenhum verificador
existe ainda**; a coluna de casa diz onde deveria ficar.

| # | Sinal observado | Critério | Verificador ou ferramenta proposto | Casa natural |
|---|---|---|---|---|
| **A-1** | Hierarquia de camadas citada como pré-requisito do rig (e o link que deveria demonstrá-la não abriu) | Camada deve declarar **tipo · lado · variante** (`Mouth_L_Open`), sem espaço, sem `Layer 1`, L/R do ponto de vista do personagem | `check-psd-layer-naming`: recusa por regex + dicionário de partes; saída em JSON para o gate de CI | `Lia Forge`, ao lado de `check-native-avatar-rig.mjs` |
| **A-2** | Rig "elástico" admirado sem demonstração de como se faz | Movimento amortecido precisa de **métrica, não de gosto**: período, amortecimento e atraso por osso/mola | `measure-secondary-motion.py`: auto-correlação de quadros de uma sequência sintética devolve `período`, `ζ` e `atraso`; limiares por perfil | `Lia Model Lab` (banco) + `Lia Forge` (gate) |
| **A-3** | Vitrine comercial de movimento sem controle de qualidade | **Teste de penetração e de repouso**: no frame extremo, peça alguma pode atravessar outra; no repouso, o rig volta à pose neutra em N quadros | Probe de oclusão sobre silhueta binarizada + norma da diferença pose(t→repouso) | `Lia Forge` |
| **A-4** | "5 frames, 2 opções de peito" | **Variante é parâmetro, não arquivo novo**: derivar N variantes do mesmo rig sem duplicar malha nem textura | Caso de teste sintético: 1 rig → 4 variantes; a ferramenta falha se `moc3`/textura duplicar | `Lia Forge` (`rig_profiles`) |
| **A-5** | Orçamento do editor alvo (Cubism Free: 100 ArtMesh, 30 partes, 30 parâmetros, warp 9×9 — números de fonte secundária, **não verificados por mim**) | Rig precisa **caber num perfil declarado** | `check-rig-budget <perfil>`: conta ArtMesh, partes, parâmetros e divisões de deformador | `Lia Forge` |
| **A-6** | Especificação NoLang: emoção/gesto → Expressions/Motions | O avatar deve expor **conjunto mínimo de tags** preenchido, não só animações soltas | `check-emotion-tag-coverage.model3.json`: ausência de tag = falha; a tabela pública do fornecedor serve de vocabulário de referência | `Lia Agent Hub` (mascote) + `Lia Studio` |
| **A-7** | Prova de autoria invocada pelo próprio autor (handcam) | **A ferramenta registra o processo, não o autor**: trilha de sessão de edição com carimbo de tempo e captura periódica do estado | Registrador local de sessão + selo de conteúdo (precedente na casa: `ink_probe.py`, `verify_lab.py`) | `Lia Forge` (recurso de autoria) |
| **A-8** | 48 h para desenhar e animar uma encomenda | **Medida de produtividade, não de arte**: tempo por personagem re-rigado vs. tempo por personagem novo | Cronômetro no pipeline de template: reuso de template tem que ser **mais barato** que o caminho direto, ou a ferramenta não se justifica | `Lia Project` (métrica) / `Lia Forge` (coleta) |

## 6. Registro real de edição × timelapse sintético

**Estado: método definido, nada medido.** Não assisti a nenhum vídeo e não baixei nenhum quadro —
por decisão de direitos, não por limitação técnica. Portanto o que segue é protocolo, e a única
aplicação real dele neste conjunto usa **metadados de ficha técnica**, não pixels.

Sinais que distinguem gravação de processo de montagem sintética, do mais barato ao mais caro:

1. **Geometria de origem.** Resolução não padrão (como o 2328×1688 do §2.1) é compatível com
   captura de região de tela; canvas de exportação costuma ser redondo (1080×1080, 1920×1080).
2. **Grade de quadros.** Gravação de tela tem taxa variável e *jitter* de timestamps; exportação
   sintética tem espaçamento uniforme.
3. **Presença e coerência do editor.** Cursor, painel de camadas e paleta devem reagir ao traço no
   mesmo instante. Painel de camadas que mostra uma camada **já completa** entre dois quadros é
   montagem, não desenho.
4. **Consistência de fundo e de iluminação.** Em handcam real, mão, caneta e luz têm física comum;
   em material composto, o fundo permanece imóvel enquanto a tela muda de escala.
5. **Assinatura de recompressão.** Encadeamento de codificadores distintos (gravação → edição →
   upload) aparece em blocos e GOPs; gravação direta tem uma assinatura só.
6. **Cadência de publicação contra história de conta.** Uma conta de 2017 com 35 mil seguidores e
   conteúdo raro é diferente de uma conta de 2021 com 6 mil seguidores e 6 posts em 36 horas.

Aplicando (3) ao que foi **lido**, a resposta para o pedido é curta: **nenhum dos 6 links é registro
de edição.** São clipes de resultado. O problema "timelapse sintético" não se apresenta aqui porque
**ninguém publicou processo** — e a própria comunidade está insatisfeita com isso (post de 26
curtidas sobre handcam é o mais fraco do conjunto, o que mede exatamente a ausência de demanda por
prova, não a ausência do problema).

**Consequência de projeto para a casa:** a aposta certa não é um detector de timelapse falso — é um
**gravador de processo** que a ferramenta de autoria produz sozinha (A-7). Detectar é trabalho
forense caro e incerto; registrar é barato enquanto o autor ainda está na sessão.

## 7. Direitos e limites

- **Nada foi incorporado.** Nenhum arquivo de mídia do conjunto entrou no repositório, no índice ou
  no catálogo. Não há URL de CDN de terceiros neste documento.
- Arte, personagens e modelos pertencem aos ilustradores e riggers nomeados. YCH é **encomenda
  comercial**: publicar a vitrine não concede reuso, estudo derivado ou redistribuição.
- Citações acima são curtas, com crédito e link, para comentário — não para republicar a obra.
- **Omiti deliberadamente** um endereço de e-mail e um telefone/ID de atendimento que apareciam na
  biografia pública de um dos perfis: contato de terceiros não pertence a repositório público.
- Observar é lícito; re-hospedar não é. Se a casa quiser estudar um quadro específico, o caminho é
  **autorização escrita do autor** e registro em `ASSET-PROVENANCE-REGISTRY.md` antes de qualquer
  cópia. Nada disso foi pedido nem obtido.
- Fontes secundárias (limites do editor em §5.1/A-5, especificação NoLang em §4) foram **lidas, não
  verificadas**: `NOT RUN`.

## 8. Pendências e o que a casa precisa refazer

| # | Pendência | Estado | Quem decide |
|---|---|---|---|
| **1** | Reabrir `2132128606457659764` com sessão autenticada do dono — é o único link que poderia ensinar algo sobre hierarquia de camadas | **NÃO RESOLVIDO** | Dono (sessão) |
| **2** | Triar o portfólio de **Apple_Teaspoon** como rigger (foi creditado no §2 como autor do clipe admirado) | NÃO EXECUTADO | Dono / próxima rodada |
| **3** | Verificar se **toyxyz3** (2,5D, YouTube) tem material de método; é o único da lista com canal de vídeo | NÃO EXECUTADO | Rodada futura |
| **4** | Escolher se **A-1** (`check-psd-layer-naming`) entra na fila como verificador do Forge; é o item de menor custo e maior reuso | NÃO EXECUTADO | Dono |
| **5** | Confirmar os **números de orçamento do editor** (A-5) na documentação oficial da Live2D antes de escrever qualquer teste que os use | NÃO EXECUTADO | Rodada futura |
| **6** | Avaliar **meiuwun** como ponte PT-BR para tutorial; nenhuma mídia foi vista | NÃO EXECUTADO | Rodada futura |

As linhas **1**, **2**, **3**, **5** e **6** do §8 subiram para a fila da casa como
`RESEARCH-BACKLOG.md` **#54 a #58**. A **#58** é achado próprio da rodada, não do pedido:
`tools/test_resource_catalog.py` não tem bloco `if __name__ == "__main__"`, então rodá-lo direto
termina com código **0 sem executar nada** — só via carregador de suíte os 10 testes rodam
(medido em 2026-12-15). A linha **4** (**A-1** / **A-7**) está dentro da **#56**, que espera decisão
do dono.

## 9. Rastreabilidade

- Base desta análise: commit `ae50e9f` · **285** arquivos `.md` · **90** relatórios externos ·
  catálogo `catalog/catalog.tsv` com **90** linhas.
- Contagens medidas nesta sessão (`tools/validate.py --today 2026-12-15`), não herdadas de notas
  anteriores: a sessão descobriu que o índice do *sandbox* estava quebrado (HEAD órfão com 1
  arquivo) e o reconstruiu antes de qualquer medição.
- Nenhum teste de produto foi executado nesta rodada; por isso **não há linha nova em
  `data/testing/test-log.tsv`** — não há objeto executável associado a esta ficha. As portas da casa
  foram corridas neste `HEAD` como checagem de que nada foi quebrado: `tools/validate.py`
  **0 erros · 0 avisos · 19 notas**, `tools/test_validate.py` **79 testes · OK**,
  `tools/test_resource_catalog.py` **10 testes · OK** (pelo carregador de suíte — ver §8, linha 4) e
  `tools/build_catalog.py --check` **em dia (90 linhas)**.
- Ficha complementar por instrução do dono. `MISSION.md` não ganhou seção; nenhuma família de ID,
  índice ou camada nova foi aberta. O único ponteiro para cá está em `RESEARCH-INDEX.md` §6.
- **Autoria:** texto, leitura das fontes e conclusões são do **agente Arena (Arena.ai)**, rodada de
  2026-12-15. O dono forneceu os links e as prioridades. As aspas traduzidas pertencem aos autores
  dos posts, com crédito na tabela do §2.
