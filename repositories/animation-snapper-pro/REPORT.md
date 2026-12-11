# Animation Snapper Pro — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-039` |
| Nome | Animation Snapper Pro |
| Tipo | outro |
| Fonte oficial | https://superhivemarket.com/products/animation-snapper-pro |
| Repositório/página | https://superhivemarket.com/products/animation-snapper-pro |
| Responsável | Melowilo Animation LTD |
| Versão analisada | Número não informado, menção histórica sem ZIP correspondente na árvore |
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
| Licença | GPL na ficha atual. Sem licença verificada da instalação histórica não datada. |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: Número não informado, menção histórica sem ZIP correspondente na árvore.
- Atual observada: Release corrente não identificada no catálogo público. A página cita a beta 1.2 do Switcher, um SKU distinto..
- Aquisição: Pro US$24,99 lista, US$16,24 observado. Preço Switcher e assentos em SKU distinto..

## 2. Funcionalidades

Snap, follow e alternância de constraints em animação, keyframes e offsets.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Vitrine 3.2–5.0. Sem declaração específica para 5.1/5.2 nem teste Windows/RX 580.

## 5. Automação e integração

Workflow de UI e constraints, sem API headless verificada. Pode operar sobre projeto isolado do usuário e retornar Action com proveniência.

## 6. Dependências e processamento

Blender, ações, constraints e presets associados; política de rede/dados não auditada.

## 7. Direitos de uso, modificação e redistribuição

C/M/R do código coberto pela GPL com obrigações. Origem e direitos das Actions, presets e rig continuam independentes.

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
| H · Pendente | identificação da versão e API |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Constraints Child Of, Bake Action e offsets nativos. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://superhivemarket.com/products/animation-snapper-pro). [Autor](https://melowilo.gumroad.com/).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
