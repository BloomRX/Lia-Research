# SquishyFX — catálogo de ferramentas do Forge

| Campo | Valor |
|---|---|
| ID | `LR-FORGE-030` |
| Nome | SquishyFX |
| Tipo | outro |
| Fonte oficial | https://superhivemarket.com/products/squishyfx |
| Repositório/página | https://superhivemarket.com/products/squishyfx |
| Responsável | auron3d |
| Versão analisada | 3.3.0, documentado e nome na árvore |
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
| Licença | GPL na ficha atual. Texto e componentes do SKU 3.3.0 não verificados. |
| Evidência | CONFIRMED para texto oficial recuperado; REPORTED para uso histórico e compatibilidade declarada; UNVERIFIED para requisitos pendentes. |

## 1. Versão e aquisição

- Histórica: 3.3.0, documentado e nome na árvore.
- Atual observada: 3.49.0 na documentação do fornecedor.
- Aquisição: Licença vigente na vitrine, US$20 lista, US$13 observado e demo limitada grátis.

## 2. Funcionalidades

Deformação secundária via modificadores, com modos de jiggle e compressão. Referência para bake de efeitos em áreas protegidas.

## 3. Aplicações potenciais

Oferecer operação opcional na capacidade existente que consome ou produz o artefato. Manter o mesmo projeto, histórico, licença e validador no Forge.

## 4. Compatibilidade

Produto atual lista 4.2–5.3; histórico atribui 5.1–5.2 à cópia 3.3.0. Windows x64/RX 580 precisa de teste.

## 5. Automação e integração

Painel Blender documentado. API Python pública estável e headless não verificados. Integração inicialmente por artefato salvo/exportado pelo usuário.

## 6. Dependências e processamento

Presets, mapas e amostras pedem leitura separada. Efeitos in-Blender, execução remota não confirmada. Não inferir fonte de dependência pela vitrine.

## 7. Direitos de uso, modificação e redistribuição

GPL da edição identificada admite C/M/R sob condições no código coberto; arte/presets incluídos e direitos exatos da 3.3.0 pendentes. Atribuir/acompanhar fonte para código redistribuído.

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
| G · Escopo bloqueado | ZIP histórico sem prova |
| H · Pendente | licença específica e componentes |

cond = condicionado à versão, licença e teste; H = falta evidência; G = bloqueado no escopo; — = sem indicação para essa via. C e D pressupõem canal e licença legítimos. Consulte a [consolidação de direitos](../../cross-project/licensing/3D-CREATE-ADDONS-AND-RIGHTS.md).

## 9. Alternativas, segurança e limitações

Soft Body/Cloth e deformação procedural no Blender. Começar com trabalho local, entradas sintéticas e autorização de cada alvo. UI, suporte Windows x64 e desempenho não se deduzem do número da versão.

## 10. Evidências

[3d-create fixado](https://github.com/BloomRX/3d-create/blob/9e4bc91f7115abb5137682e5814c170dd2f670ba/plugins/README.md) · [Ficha oficial](https://superhivemarket.com/products/squishyfx). [Documentação oficial e changelog](https://superhivemarket.com/products/squishyfx/docs).
A confirmação é documental. O pacote histórico, modelos, arte de exemplo e assets dos fornecedores ficaram fora da coleta.
