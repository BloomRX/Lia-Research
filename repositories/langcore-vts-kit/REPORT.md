# langcore-vts-kit v0.1.0 — conversão de pacote LangCore para modelo VTube Studio via PSD2Live, com Cubism Core baixado só na máquina do usuário

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-054` |
| Nome | `BEIzzI-awa/langcore-vts-kit` — release `v0.1.0` |
| Tipo | repositório de scripts Python/Node conduzidos por agente de código (Windows) |
| Fonte oficial | https://github.com/BEIzzI-awa/langcore-vts-kit |
| Responsável | `BEIzzI-awa` (também autor dos PRs #74, #78 e #92 do LangCore) |
| Versão analisada | tag `v0.1.0` → `6ff3986ad3af7f16aedbd727b77ffcc174200db9` (commit único, 2026-12-11T02:15:49Z) |
| SHA completo | `6ff3986ad3af7f16aedbd727b77ffcc174200db9` |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · tag e HEAD de `main` conferidos por API em 2026-12-11 |
| HEAD atual | `6ff3986ad3af7f16aedbd727b77ffcc174200db9` |
| Upstream conferido | 2026-12-11 · HEAD igual à versão lida; asset `langcore-vts-kit-0.1.0.zip` (51.740 B) com digest `sha256:bd0c6ae40d25957ae33357b913bdd1d3b89e5ab1a29bb35215b274f5db371a8f`, igual ao fixado em `get-vts-kit.py` do LangCore v1.1.0 |
| Categoria | conversão PSD → Live2D (PSD2Live), exportação para VTube Studio, QA de modelo |
| Projetos beneficiados | Lia Forge (rota opcional de exportação Live2D e padrões de QA) e Lia Studio (padrão de bootstrapper e de relatório em tarefas conduzidas por agente) |
| Licença | **MIT** para os scripts e documentos do repositório (`LICENSE`, © 2026 BEIzzI-awa). Componentes baixados no uso têm licenças próprias: PSD2Live 3.8.2 GPL-3.0; Live2D Cubism Core sob Live2D Proprietary Software License Agreement v2.1 (2025-02-03); Node.js MIT; PixiJS 6.5.10 e pixi-live2d-display 0.4.0 MIT; pillow, numpy e playwright com licenças próprias |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **ADAPT** · adotar os padrões (bootstrap com hash fixado, componente proprietário só na máquina do usuário, relatório PASS/AVISO/FALHA/PULADO, portão de revisão humana) e manter PSD2Live como programa externo opcional; não incorporar Cubism Core |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-12-11 |
| Última verificação | 2026-12-11 |
| Próxima revisão | 2027-01-11 |
| Confiança | Alta para licenças, hashes e fluxo lidos. Nenhuma para a conversão real, que não foi executada |

## 1. O que o kit faz

Recebe o pacote exportado pelo LangCore (`LR-FORGE-053`): PSD em camadas, `parts.json`, `parameters.json` e expressões. Produz uma pasta de modelo Live2D que o VTube Studio carrega. `convert.py` executa sete etapas: PSD2Live importa o PSD, aplica tags por ID de parte, gera e consolida o rig e exporta; corrige bordas transparentes do atlas; lê faixas de parâmetro com Cubism Core; monta a pasta do modelo com expressões convertidas e atalhos 1–7; verifica arquivos, referências e camadas de alternância; renderiza uma folha por expressão; escreve relatório. `install.py` copia para o VTube Studio só depois da revisão humana. [README](https://github.com/BEIzzI-awa/langcore-vts-kit/blob/6ff3986ad3af7f16aedbd727b77ffcc174200db9/README.md) · [Regras para o agente](https://github.com/BEIzzI-awa/langcore-vts-kit/blob/6ff3986ad3af7f16aedbd727b77ffcc174200db9/vts-kit/AGENTS.md)

## 2. Evidência no código (leitura estática)

| Peça | Arquivo | Observação |
|---|---|---|
| Dependências e hashes | `vts-kit/setup.py` | PSD2Live `v3.8.2` portable x64 `6714f777…c700` e arm64 `5d3c4ec9…13c3`, iguais aos digests publicados na release PSD2Live; Node 22.24.0 e PixiJS/pixi-live2d-display com SHA-256; **Cubism Core sem hash**, porque a Live2D atualiza o arquivo no mesmo endereço (`cubism.live2d.com/sdk-web/cubismcore/live2dcubismcore.min.js`) |
| Ponte PSD2Live | `vts-kit/lib/p2l_session.py`, `p2l_steps.py`, `p2l_process.py`, `p2l_review.py` | PSD2Live roda como processo separado e é operado pela interface MCP dele |
| QA | `lib/core_check.mjs`, `toggle_check.mjs`, `param_probe.mjs`, `texture_check.py`, `expression_sheet.py` | Carga pelo Core, isolamento de camadas de alternância, sondagem de parâmetros, sangria de textura, folhas de expressão |
| Montagem | `lib/assemble.py`, `studio_expressions.py`, `studio_tags.py` | Conversão de expressões e tags do LangCore para o modelo |

Instalação em `~/.langcore-vts-kit` (variável `VTS_KIT_TOOLS`), sem privilégio de administrador e sem mudança de sistema. [setup.py](https://github.com/BEIzzI-awa/langcore-vts-kit/blob/6ff3986ad3af7f16aedbd727b77ffcc174200db9/vts-kit/setup.py) · [Release PSD2Live 3.8.2](https://github.com/tsunehimatoi/psd2live/releases/tag/v3.8.2)

## 3. O que o autor declara verificado e não verificado

Verificado pelo autor: personagem padrão do LangCore (47 camadas) de ponta a ponta, carregado no VTube Studio, sete expressões testadas. Não executado pelo autor: os downloads reais de `setup.py --install`, personagens com props ocultos por padrão e texturas em múltiplos da tela. Não confirmado: face tracking por câmera, **lip sync** e atalhos de movimento no VTube Studio. O kit não implementa lip sync: o lip sync com código na cadeia é o do LangCore no navegador (`LR-FORGE-053` §2); o do VTS depende dos parâmetros de boca exportados, sem prova.

## 4. Licença por componente

| Componente | Licença | Fonte primária | Consequência para a Lia |
|---|---|---|---|
| Scripts e docs do kit | MIT | [`LICENSE`](https://github.com/BEIzzI-awa/langcore-vts-kit/blob/6ff3986ad3af7f16aedbd727b77ffcc174200db9/LICENSE) | Leitura e reaproveitamento com aviso de copyright |
| PSD2Live 3.8.2 | GPL-3.0 (`LICENSE` na tag `v3.8.2`); subprojetos `format-compile`, `format-eval`, `format-model` em MIT; pasta `licenses/CubismSdkForJava-5-r.5/` com as licenças Live2D | [`LICENSE`](https://github.com/tsunehimatoi/psd2live/blob/v3.8.2/LICENSE) · [`THIRD_PARTY_NOTICES.md`](https://github.com/tsunehimatoi/psd2live/blob/v3.8.2/THIRD_PARTY_NOTICES.md) | Só como programa externo opcional, nunca ligado ao código do Forge. O aviso diz que o repositório não embute binários proprietários Cubism e que o renderizador nativo exige SDK fornecido pelo usuário. Se o portable Windows embute Cubism SDK for Java **não foi verificado** (binário não baixado) |
| Live2D Cubism Core | Live2D Proprietary Software License Agreement v2.1, revisado em 2025-02-03 | [Contrato (EN)](https://www.live2d.com/eula/live2d-proprietary-software-license-agreement_en.html) | Ver §5. O kit não redistribui o Core: baixa da Live2D para a máquina do usuário |
| PixiJS 6.5.10, pixi-live2d-display 0.4.0 | MIT | npm via jsDelivr, hashes em `setup.py` | Sem restrição relevante; `pixi-live2d-display` depende do Core para Cubism 4 |
| Node.js 22.24.0 | MIT (com componentes de terceiros próprios) | nodejs.org | Sem restrição relevante |

## 5. Live2D Cubism: restrições comerciais (fontes primárias)

Lido em 2026-12-11 no contrato proprietário v2.1 e na página de licença do SDK:

- §2.1: publicar ou distribuir trabalho derivado, pessoal ou comercial, exige um **Live2D Publication License Agreement**, salvo isenção do §2.2.
- §1.21–1.24 e §2.2: usuários gerais e pequenas empresas com vendas abaixo de **10 milhões de ienes** podem ser isentos, a critério da Live2D; acima disso há aviso obrigatório e taxa por porte (§2.3).
- §1.5, §2.1 e §6.3: **Expandable Application** — aplicativo que carrega número indefinido de modelos, como avatar, streaming ou geração de vídeo — exige solicitação e aprovação prévia da Live2D e fica **fora da isenção** de pequena empresa.
- §5: só o "Redistributable Code" listado em `RedistributableFiles.txt` pode ser redistribuído, junto do trabalho derivado e com termos equivalentes impostos ao usuário final. §6.4 proíbe engenharia reversa.
- A [página de licença do SDK](https://www.live2d.com/en/sdk/license/) confirma isenção para indivíduos e pequenas empresas "exceto Expandable Application", licença exigida só no lançamento e contrato concluído pelo menos um mês antes. A página não mostra versão nem data além do rodapé de copyright.

Consequência: um Studio ou Desktop Lia que carregue modelos Live2D arbitrários com Cubism Core seria provavelmente Expandable Application e exigiria aprovação da Live2D antes de qualquer distribuição, independentemente do faturamento. O Forge pode **exportar** arquivos (PSD, JSON de partes) sem o Core. Gerar `.moc3` via PSD2Live, abrir com o Core ou distribuir runtime Cubism são passos separados que pedem decisão do Lucas.

## 6. Transferência para o Forge

| O que levar | Onde (`Lia-Forge` `origin/main` `3d6f8a3`) | Licença/risco | Aceite |
|---|---|---|---|
| Bootstrap de ferramenta externa com versão e SHA-256 fixados, consentimento antes de baixar, recusa de caminho fora do destino e diretório de ferramentas removível | `scripts/` e `shared/adapters/`, junto de `scripts/validation/*` | MIT: reimplementar o padrão | Hash alterado → nada extraído e erro distinto; zip com `../` → recusado; segunda execução da mesma versão → no-op |
| Rota opcional PSD → Live2D via PSD2Live como **processo externo** | adaptador opcional, desligado por padrão | GPL-3.0 do PSD2Live (processo separado); Cubism Core proprietário na máquina do usuário | Roda só com consentimento; relatório de perdas por etapa; nenhum binário Live2D no repositório nem no pacote do Forge |
| QA de modelo: isolamento de camadas de alternância, sangria de textura no atlas, folha de expressões (repouso, fala, cabeça virada) para revisão humana | `shared/qa/spritesheet.mjs`, `shared/rig2d/core.mjs` | MIT para o padrão | Fixture com camada de alternância mal ligada falha; atlas com borda transparente sem extrusão gera aviso |
| Relatório PASS/AVISO/FALHA/PULADO com "o que ainda precisa de olho humano" | saída dos gates do Forge | — | Toda etapa pulada aparece como PULADO, nunca como PASS |

## 7. Transferência para o Studio

O `vts-kit/AGENTS.md` é um bom modelo de brief para tarefa conduzida por agente: pré-condições explícitas, consentimento antes de baixar ou instalar, proibição de declarar feito o que não foi feito e lista de verificações humanas pendentes. O Studio pode adotar a mesma forma nos briefs de workers. Não há código a integrar.

## 8. Riscos

Kit com um dia de vida, um commit e uma estrela: manutenção incerta. Só Windows. O Core sem hash fixado permite mudança silenciosa de binário entre execuções. PSD2Live portable de ~150 MB não auditado. Lip sync e face tracking no VTS sem prova. Qualquer uso pela Lia de runtime Cubism cai no §5.

## 9. Estado de execução

Revisão estática por API: tag, árvore, `LICENSE`, `README.md`, `vts-kit/AGENTS.md`, `vts-kit/setup.py` e metadados das releases do kit e do PSD2Live. Contrato Live2D e página de licença lidos na web. Nenhum zip baixado, nenhum script executado.

## 10. Disposição

**ADAPT** para padrões, sem dependência. Evidência: links fixados aos SHAs acima; destino por produto no [pacote de transferência](../../audits/TRANSFER-PACKAGE-2026-12-11.md).
