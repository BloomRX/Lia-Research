# Prova de movimento, contato e áudio

A fixture própria `fixture.json` descreve tecido simples por partículas, restrições e um colisor. O código compara prévia e bake com iterações diferentes e transforma contato em evento, bake, WAV e SVG. A segunda prova usa uma esfera e uma superfície fixa com Rapier e Jolt WASM. Ambas medem reprodutibilidade no host e escopo sintético conhecido.

## Reprodução Linux ou Windows

Python 3.11+ para a primeira prova. Execute a partir deste diretório e use `python3` no Linux ou `py -3` no Windows.

```
python3 -B motion_lab.py --out build
npm ci --prefix rigid --ignore-scripts --no-audit --no-fund
node rigid/probe.mjs build
```

A parte de física rígida usa Node e os pacotes fixados no lock. Em Windows, registrar OS, build, CPU, Node e dependências sem presumir que os hashes vão coincidir com o Linux.

## Aceites e evidência

- XPBD sintético, erro máximo relativo de aresta de 5,88% no preview e 3,93% no bake. Houve repetição exata no host por variante e penetração mínima ao nível do arredondamento numérico para o colisor usado. [Medições](results/results.json)
- O contato ocorreu no tick 148.000. VFX entra no primeiro quadro disponível e o áudio começa na primeira amostra não nula após o evento. [JSON do evento](results/contact-event.json) · [Evidência visual](results/contact.svg)
- Rapier 0.21.0 e Jolt 1.1.2 WASM registraram contato no passo 61 e replay igual no próprio backend a sete casas. Trace, demora e snapshots dependem de configuração e build. [Medições](results/rigid-results.json)

A fixture cobre um tecido e um caso rígido simples. Colisão entre peças de tecido, rig humanoide, retarget, GPU, validação Windows, arte final e consumo em jogo exigem ensaios próprios.
