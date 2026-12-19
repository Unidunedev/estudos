# 🥤 JavaScript

> Dono(a) da pasta: @clehdev · Nível: iniciante → assíncrono

## O que é

JavaScript é a linguagem da **web**: todo site que você abre roda JavaScript. Também roda em **servidores** (Node.js) e **apps** (React Native, Electron). No Café de Estudos ele é o refrigerante de cola: está em todo lugar e, de vez em quando, dá um susto. Leia o **[sobre o JavaScript](sobre.md)**: história, onde se usa, frameworks e o que os cursos raramente contam.

## Antes de começar

- [ ] Ler os [fundamentos](../../fundamentos/)
- [ ] Ter feito (ou estar fazendo) a [lógica de programação](../../disciplinas/logica/)
- [ ] Instalar o Node.js: [Windows](instalacao/windows.md) · [Mac](instalacao/mac.md)

## Roteiro

O material desta linguagem fica no **[Café de Estudos](https://estudos.unidunedev.workers.dev/javascript)**, com exemplos que rodam no navegador, quiz e cartões de revisão. Aqui ficam os desafios com correção automática.

| # | Assunto | Material | Desafios |
|---|---|---|---|
| 1 | `console.log`, `let` e `const`, tipos e template strings | [01 · Primeiros passos](https://estudos.unidunedev.workers.dev/javascript/primeiros-passos) | [01 · Olá, Node](desafios/01-ola-node/) |
| 2 | `if`, `===`, ternário, `for` e `for...of` | [02 · Decisões e repetições](https://estudos.unidunedev.workers.dev/javascript/decisoes-e-repeticoes) | Os de [lógica](../../disciplinas/logica/) (em JavaScript!) |
| 3 | Arrays, objetos, `map`/`filter`/`reduce` e JSON | [03 · Arrays e objetos](https://estudos.unidunedev.workers.dev/javascript/arrays-e-objetos) | [02 · Contador de pedidos](desafios/02-contador-de-pedidos/) |
| 4 | Textos: `trim`, `split`, `slice` | [04 · Strings](https://estudos.unidunedev.workers.dev/javascript/strings) | [02 · Contador de pedidos](desafios/02-contador-de-pedidos/) |
| 5 | Funções, arrow functions e callbacks | [05 · Funções](https://estudos.unidunedev.workers.dev/javascript/funcoes) | [Lógica 06 · Fatorial](../../disciplinas/logica/desafios/06-fatorial/) |
| 6 | DOM, eventos e formulários | [06 · O navegador e o DOM](https://estudos.unidunedev.workers.dev/javascript/o-navegador-e-o-dom) | — (roda no navegador) |
| 7 | Promises, `async`/`await` e `fetch` | [07 · Assíncrono e fetch](https://estudos.unidunedev.workers.dev/javascript/assincrono-e-fetch) | ⏳ quer criar um? |

> ⏳ Escreveu um resumo bom? A pasta `material/` está esperando o primeiro. Veja o [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Como rodar

```bash
node programa.js
```

## Nos desafios

- O arquivo se chama `seu-username.js`.
- A entrada chega pelo **teclado** (stdin). O jeito mais simples de ler tudo no Node.js:

```javascript
const { readFileSync } = require("node:fs");
const linhas = readFileSync(0, "utf8").split("\n").map((linha) => linha.trim());
```

- Use `.trim()` em cada linha: no Windows, as linhas terminam com um `\r` escondido.
- Mostre só o que o enunciado pede com `console.log`, sem mensagens como "Digite seu nome".

## Quer mais treino?

A trilha de JavaScript do **[Exercism](https://exercism.org/tracks/javascript)** é gratuita, roda no navegador e tem mentoria voluntária. Resolva sem IA e compare depois.

---

[⬅️ Início](../../README.md)
