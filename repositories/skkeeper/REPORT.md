# SKkeeper — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-026` |
| Nome | SKkeeper |
| Tipo | repositorio |
| Fonte oficial | https://extensions.blender.org/add-ons/shapekey-keeper/ |
| Repositório/página | https://github.com/smokejohn/SKkeeper |
| Responsável | Johannes Rauch / smokejohn |
| Versão analisada | 1.8.2, documentado e nome na árvore |
| SHA completo | d8edbee1f79899e87963c4c532f5364868d9342e |
| HEAD atual | d8edbee1f79899e87963c4c532f5364868d9342e |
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
| Licença | GPL-3.0-or-later, manifesto e LICENSE fixados |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 1.8.2, documentado e nome na árvore.
- Atual observada: 1.8.2.
- Aquisição: Grátis, Blender Extensions e release oficial.

## 2. Funcionalidades

Aplica modificadores preservando shape keys e drivers. Topologia e quantidade de vértices precisam permanecer compatíveis em todas as formas.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

4.2+ no manifesto; Windows x64 candidato, sem ensaio RX 580

## 5. Automação e integração

Operadores Object do add-on; adaptar por allowlist e testar poll/headless. Nenhuma API externa estável comprovada.

## 6. Dependências e processamento

Python/bpy. Sem necessidade remota documentada no fluxo básico. Imagens de documentação ficam fora do build pelo manifesto.

## 7. Direitos de uso, modificação e redistribuição

C/M/R do código comprovadas condicionadas à GPL; reter copyright, GPL, avisos de alterações e fonte correspondente ao distribuir. Geometria e morphs retêm a proveniência das entradas.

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
| H · Pendente | Windows e conjunto exato do release |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Shape keys nativas, Data Transfer e bake controlado. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://extensions.blender.org/add-ons/shapekey-keeper/). [Manifesto da tag](https://github.com/smokejohn/SKkeeper/blob/d8edbee1f79899e87963c4c532f5364868d9342e/blender_manifest.toml) · [Releases](https://github.com/smokejohn/SKkeeper/releases).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
