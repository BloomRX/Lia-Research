# Leitura seletiva com recibo e cache

Hipótese nova em relação aos ensaios de compactação R03/R06. Uma projeção por requisitos pode conservar os seis sinais críticos e invalidar por evidência ou política, sem recarregar uma nota irrelevante. A lista de registros necessários é um oráculo declarado na fixture. Descoberta automática desses registros ainda exige avaliação externa.

```sh
python3 -B context_lab.py --out resultados.json --repeat 7
```

O baseline usa o JSON completo. O controle negativo corta o envelope por prefixo no orçamento de 4.600 bytes. A projeção compara proveniência e revisão dos dez registros exigidos e preserva literalmente os seis sinais críticos. O JSON completo usou 136.659 bytes. O prefixo usou 4.600 bytes, perdeu os seis sinais e ficou ilegível como JSON. A projeção usou 2.343 bytes com dez registros válidos e seis sinais preservados. O excesso em um campo crítico foi recusado. A repetição e uma nota irrelevante acertaram o cache. Alterar o aviso relevante ou a política invalidou-o.

Execução local Linux CPU, Python 3.12.16. As sete amostras de duração são de toda a suíte. O cache é local, em memória, e o teste não representa concorrência, palavras consumidas pelo modelo nem cobrança real. Para avaliar com Alethe v19 e a trilha de leitura seletiva do Hub, compare as mesmas operações com escopo, direitos e orçamento fixados, judge humano cego, número de chamadas, estatísticas de uso do provedor e adversários com erros, avisos e atualizações de versão. Mantenha os controles de orçamento antes do despacho e o log bruto sob autorização.
