# CharMorph — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-046` |
| Nome | CharMorph |
| Tipo | repositorio |
| Fonte oficial | https://github.com/Upliner/CharMorph/releases |
| Repositório/página | https://github.com/Upliner/CharMorph |
| Responsável | Upliner / Michael Vigovsky e contribuidores |
| Versão analisada | Referência a v0.4+, sem instalação registrada |
| SHA completo | 7ede34e9d62ab0ff643ae45b94ca706543dec99e |
| HEAD atual | ec5e13dcd5a7330b35fa7474b3abd2f406d77bd2 |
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
| Licença | GPLv3 no código, licença por personagem. MB-Lab AGPLv3 conforme arquivo e Vitruvian CC0 em repo separado. |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: Referência a v0.4+, sem instalação registrada.
- Atual observada: 0.4.0-3 release estável observada. Base analisada v0.4.0..
- Aquisição: Grátis, upstream e bases separadas.

## 2. Funcionalidades

Geração paramétrica e rig depois da finalização. Base escolhida altera direitos de uso da saída.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Compatibilidade 4.4 só indicativa do histórico. Blender/Windows/RX 580 sem validação.

## 5. Automação e integração

Add-on Blender, sem API headless estável verificada; registrar ID e hash da base antes de chamar.

## 6. Dependências e processamento

Blender, Rigify opcional e dados de personagem específicos. Repos auxiliares e base têm licença independente.

## 7. Direitos de uso, modificação e redistribuição

C/M/R possível por licença de camada. Rota comercial flexível com base CC0 verificada. Para bases MB-Lab, não presumir saída redistribuível sem as condições AGPL declaradas.

C/M/R significa uso comercial, modificação e redistribuição, sempre no escopo de código, asset, dependência e versão descritos. Fonte instalável e direitos do resultado são verificações independentes.

## 8. Opções de integração

| Via | Parecer |
|---|---|
| A · Incorporar | cond |
| B · Instalador | H |
| C · Origem oficial | sim |
| D · Licença do usuário | — |
| E · Somente pesquisa | — |
| F · Alternativa aberta | sim |
| G · Escopo bloqueado | uso de base com termos incompatíveis |
| H · Pendente | licença/hash da base e ensaio |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

MPFB core CC0 ou base própria. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/docs/ANIME_RECIPES.md) · [Ficha oficial](https://github.com/Upliner/CharMorph/releases). [Licença pinada do programa e das bases](https://github.com/Upliner/CharMorph/blob/7ede34e9d62ab0ff643ae45b94ca706543dec99e/license.txt) · [Vitruvian](https://github.com/Upliner/CharMorph-Vitruvian).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
