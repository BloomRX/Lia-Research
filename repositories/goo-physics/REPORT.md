# Goo Physics — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-038` |
| Nome | Goo Physics |
| Tipo | outro |
| Fonte oficial | https://superhivemarket.com/products/goo-physics |
| Repositório/página | https://superhivemarket.com/products/goo-physics |
| Responsável | DillonGoo Studios |
| Versão analisada | 1.0, menção histórica sem ZIP correspondente na árvore |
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
| Licença | GPL na ficha do add-on; Goo Engine é outro produto. Termos de presets e 1.0 exata pendentes. |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 1.0, menção histórica sem ZIP correspondente na árvore.
- Atual observada: 1.0.6 no changelog público (27 ago 2026)..
- Aquisição: US$20 lista, US$13 observado.

## 2. Funcionalidades

Cadeias, colliders, bake e deformação estilizada com Geometry Nodes. Testar escalas do rig e reinício de simulação.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Vitrine 4.1–5.2. Goo Engine opcional, FAQ 4.1–4.4. Windows/Eevee/RX 580 pendentes.

## 5. Automação e integração

UI do add-on e bake informados. Operadores/identificador estável e headless sem verificação.

## 6. Dependências e processamento

bpy/Geometry Nodes; presets/colliders podem ser conteúdo. Dependências e política de rede da edição não auditadas.

## 7. Direitos de uso, modificação e redistribuição

Direitos C/M/R da porção GPL se confirmada na edição; avisos e fonte. Rigs/modelos e presets 3D permanecem com seus próprios termos.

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
| G · Escopo bloqueado | — |
| H · Pendente | versão exata e testes de bake |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Wiggle Bones / Jiggle Physics e spring bones VRM quando aplicável. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://superhivemarket.com/products/goo-physics). [FAQ](https://superhivemarket.com/products/goo-physics/faq).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
