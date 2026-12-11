# Jiggle Maker — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-035` |
| Nome | Jiggle Maker |
| Tipo | outro |
| Fonte oficial | https://superhivemarket.com/products/jigglemaker |
| Repositório/página | https://superhivemarket.com/products/jigglemaker |
| Responsável | Lewdineer |
| Versão analisada | 2.2.2, documentado e nome na árvore |
| SHA completo | — |
| HEAD atual | — |
| Proveniência do SHA | **INCOMPLETA_ORGANIZACAO** · ficha de fornecedor ou extensão, sem SHA de distribuição verificado |
| Proveniência | [3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) + fonte oficial. Datas, versão e preço são da consulta. |
| Categoria | ferramenta de produção de personagem e licenciamento |
| Projetos beneficiados | Lia Forge, Lia Research |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **ADAPT** · ver vias e restrições abaixo |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-11-29 |
| Última verificação | 2026-11-29 |
| Próxima revisão | 2027-02-25 (antes de homologar ou distribuir qualquer versão) |
| Licença | GPL na ficha atual. Presets e meshes anunciados incluídos, licença da cópia 2.2.2 e dessas camadas não verificadas. |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 2.2.2, documentado e nome na árvore.
- Atual observada: Oferta Full atual; 2.2.2 histórico, número corrente não comprovado na vitrine.
- Aquisição: Full US$29,99 lista, US$19,49 observado. Demo grátis no marketplace e Gumroad do autor..

## 2. Funcionalidades

Simulação de tecidos e deformações secundárias, presets/meshes auxiliares e bake.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Vitrine atual Blender 4.2–5.2. Windows x64/RX 580 sem teste. Simulação pode consumir CPU/memória em cenas grandes.

## 5. Automação e integração

Gumroad e Superhive documentam UI. API de automação pública não verificada. Rota de intercâmbio através de bake de uma fixture própria.

## 6. Dependências e processamento

Blender (Cloth, deformadores e bake), presets e malhas base mencionados. Rede obrigatória na execução básica não evidenciada.

## 7. Direitos de uso, modificação e redistribuição

GPL permite C/M/R do código coberto sob condições. Confirmar presets, shapes e malhas antes de publicar resultado. Compra individual dá aquisição oficial e escopo conforme versão contratada.

C/M/R significa uso comercial, modificação e redistribuição, sempre no escopo de código, asset, dependência e versão descritos. Fonte instalável e direitos do resultado são verificações independentes.

## 8. Opções de integração

| Via | Parecer |
|---|---|
| A · Incorporar | H |
| B · Instalador | H |
| C · Origem oficial | cond |
| D · Licença do usuário | cond |
| E · Somente pesquisa | — |
| F · Alternativa aberta | sim |
| G · Escopo bloqueado | ZIP/presets sem prova |
| H · Pendente | licença exata e bake exportável |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Jiggle Physics, Wiggle Bones e Cloth nativo. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://superhivemarket.com/products/jigglemaker). [Demo oficial](https://lewdineer.gumroad.com/l/JiggleMaker2_0).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
