# MPFB2 (MakeHuman Plugin for Blender) — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-045` |
| Nome | MPFB2 (MakeHuman Plugin for Blender) |
| Tipo | repositorio |
| Fonte oficial | https://extensions.blender.org/add-ons/mpfb/ |
| Repositório/página | https://github.com/makehumancommunity/mpfb2 |
| Responsável | MakeHuman Community |
| Versão analisada | 2.0.18 citado; sem declaração de uso efetivo ou pacote no commit |
| SHA completo | d0a32e57a7f915cb2f2b95410e2117648c7bbb7e |
| HEAD atual | d9648f3257a0b9712281d466245f30d656250154 |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · release vinculada por tags/commits; cópia histórica não comparada byte a byte |
| Proveniência | [3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/docs/ANIME_RECIPES.md) + fonte oficial. Datas, versão e preço são da consulta. |
| Categoria | ferramenta de produção de personagem e licenciamento |
| Projetos beneficiados | Lia Forge, Lia Research |
| Estado da pesquisa | DOCUMENTED |
| Resultado de execução | STATIC_REVIEW_ONLY |
| Recomendação | **ADAPT** · ver vias e restrições abaixo |
| Decisão de adoção | — nenhuma registrada |
| Data | 2026-11-29 |
| Última verificação | 2026-11-29 |
| Próxima revisão | 2027-02-25 (antes de homologar ou distribuir qualquer versão) |
| Licença | Código GPL-3.0-or-later, base/core asset CC0 no LICENSE.md fixado. Packs independentes por item. |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 2.0.18 citado; sem declaração de uso efetivo ou pacote no commit.
- Atual observada: 2.0.18 release oficial, HEAD posterior.
- Aquisição: Grátis, Blender Extensions.

## 2. Funcionalidades

Gerador humano paramétrico com roupas, presets e rig. Alternativa de base própria onde direitos do item são claros.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Blender 4.2+ no histórico/oferta, candidato Windows sem benchmark RX 580/16 GB.

## 5. Automação e integração

Extensão Blender. Testar operadores e tipos de rig dentro do backend existente. Nenhuma dependência de publicação de avatar.

## 6. Dependências e processamento

bpy e assets core CC0. Downloads de bibliotecas adicionais devem ser separados e resolvidos por licença.

## 7. Direitos de uso, modificação e redistribuição

C/M/R GPL do código com fonte/aviso. Core CC0 permite uso e alteração sem atribuição obrigatória. Assets comunitários não recebem essa autorização por associação.

C/M/R significa uso comercial, modificação e redistribuição, sempre no escopo de código, asset, dependência e versão descritos. Fonte instalável e direitos do resultado são verificações independentes.

## 8. Opções de integração

| Via | Parecer |
|---|---|
| A · Incorporar | cond |
| B · Instalador | cond |
| C · Origem oficial | sim |
| D · Licença do usuário | — |
| E · Somente pesquisa | — |
| F · Alternativa aberta | sim |
| G · Escopo bloqueado | — |
| H · Pendente | direitos de packs externos e Windows |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Base própria/Bloom e Vitruvian CC0 específico. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/docs/ANIME_RECIPES.md) · [Ficha oficial](https://extensions.blender.org/add-ons/mpfb/). [Licença pinada](https://github.com/makehumancommunity/mpfb2/blob/d0a32e57a7f915cb2f2b95410e2117648c7bbb7e/LICENSE.md) · [Licença da MakeHuman Community](https://www.makehumancommunity.org/about/license.html).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
