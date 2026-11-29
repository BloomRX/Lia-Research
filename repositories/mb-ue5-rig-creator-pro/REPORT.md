# MB UE5 Rig Creator Pro — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-040` |
| Nome | MB UE5 Rig Creator Pro |
| Tipo | outro |
| Fonte oficial | https://www.artstation.com/marketplace/p/Oy5m9/magic-bone-ue5-rig-creator |
| Repositório/página | https://www.artstation.com/marketplace/p/Oy5m9/magic-bone-ue5-rig-creator |
| Responsável | Magic Bone Tools |
| Versão analisada | 3.0.9, menção histórica sem ZIP correspondente na árvore |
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
| Licença | Extended Commercial License identificada para variantes Indie/Studio; alcance por assento e dados incluídos exige conferir pedido. |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 3.0.9, menção histórica sem ZIP correspondente na árvore.
- Atual observada: 3.1.0 listado na página do produto.
- Aquisição: US$25 Indie e US$39 Studio na ArtStation.

## 2. Funcionalidades

Gera e prepara rig com convenções UE5. Fazer teste contra importador UE5 com skeleton e retarget de referência.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Ferramenta Blender voltada ao UE5. Matriz atual Blender/Windows/RX 580 da variante não comprovada.

## 5. Automação e integração

Autor descreve workflow interativo. API Python externa e modo headless não comprovados. Integrar inicialmente via FBX validado.

## 6. Dependências e processamento

Blender/UE5, armaduras, templates e materiais incluídos precisam de termos próprios. Infraestrutura adicional não comprovada.

## 7. Direitos de uso, modificação e redistribuição

Aquisição comercial por SKU. Reuso da distribuição ou templates requer escopo explícito. Modificação de output permitido dentro dos termos, mas alterações/redistribuição do add-on não autorizadas por esta evidência.

C/M/R significa uso comercial, modificação e redistribuição, sempre no escopo de código, asset, dependência e versão descritos. Fonte instalável e direitos do resultado são verificações independentes.

## 8. Opções de integração

| Via | Parecer |
|---|---|
| A · Incorporar | — |
| B · Instalador | G |
| C · Origem oficial | cond |
| D · Licença do usuário | cond |
| E · Somente pesquisa | — |
| F · Alternativa aberta | sim |
| G · Escopo bloqueado | pacote e templates sem autorização |
| H · Pendente | contrato exato e compatibilidade |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Rigify ou Bloom rig + perfis + ferramentas UE5 do comprador. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://www.artstation.com/marketplace/p/Oy5m9/magic-bone-ue5-rig-creator). [EULA do marketplace](https://www.artstation.com/marketplace-product-eula).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
