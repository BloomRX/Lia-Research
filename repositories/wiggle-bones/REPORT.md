# Wiggle Bones — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-027` |
| Nome | Wiggle Bones |
| Tipo | repositorio |
| Fonte oficial | https://extensions.blender.org/add-ons/wiggle-bones/ |
| Repositório/página | https://github.com/Hans-xwh/wiggle-bones |
| Responsável | Hans_Xwh |
| Versão analisada | 1.1.2, documentado e nome na árvore |
| SHA completo | 7952297b573d966384c00de41e0ca8a8be812c47 |
| HEAD atual | 7952297b573d966384c00de41e0ca8a8be812c47 |
| Proveniência do SHA | **INFORMADO_NO_RELATORIO** · release vinculada por tags/commits; cópia histórica não comparada byte a byte |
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
| Licença | GPLv3 publicado na tag |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 1.1.2, documentado e nome na árvore.
- Atual observada: 1.1.2.
- Aquisição: Grátis, Blender Extensions e release oficial.

## 2. Funcionalidades

Física secundária por ossos, substituto do Wiggle 2 no 3d-create. Validar bake, reset e migração de propriedades antigas.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Blender 4.2+ listado pela plataforma; refactor para Blender 5. Windows x64 e RX 580 sem execução.

## 5. Automação e integração

UI de Blender, add-on Python. Tratar operador e estado de contexto como investigáveis, API headless sem confirmação.

## 6. Dependências e processamento

bpy e simulador local; GPU AMD sem requisito particular identificado. Termos do rig e de presets externos por item.

## 7. Direitos de uso, modificação e redistribuição

C/M/R do código sob GPL; conservar GPL, copyright, alterações e fonte correspondente. Animar entrada própria e testar conteúdo embutido no artefato.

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
| H · Pendente | bake headless e Windows |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Spring/constraints nativas ou Jiggle Physics. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://extensions.blender.org/add-ons/wiggle-bones/). [Licença no commit](https://github.com/Hans-xwh/wiggle-bones/blob/7952297b573d966384c00de41e0ca8a8be812c47/LICENSE) · [Releases](https://github.com/Hans-xwh/wiggle-bones/releases).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
