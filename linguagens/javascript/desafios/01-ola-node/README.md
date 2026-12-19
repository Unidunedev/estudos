# 01 · Olá, Node

> Nível: ⭐ · Assuntos: ler a entrada, template strings · Criado por: @clehdev

## Enunciado

Leia o **nome** de uma pessoa e dê as boas-vindas a ela.

## Entrada

Uma linha com o nome (pode ter espaços, como `Maria Clara`).

## Saída

```
Ola, NOME! Bem-vindo(a) ao JavaScript.
```

Sem acento, para evitar problemas de codificação no terminal do Windows.

## Exemplos

| Entrada | Saída |
|---|---|
| `Ana` | `Ola, Ana! Bem-vindo(a) ao JavaScript.` |
| `Maria Clara` | `Ola, Maria Clara! Bem-vindo(a) ao JavaScript.` |

## 💡 Dicas

<details>
<summary>Dica 1: como ler a entrada</summary>

No Node.js, o jeito mais simples é ler tudo de uma vez:

```javascript
const { readFileSync } = require("node:fs");
const entrada = readFileSync(0, "utf8");
```

O `0` significa "o teclado" (a entrada padrão). Não esqueça de tirar os espaços e quebras de linha das pontas.

</details>

<details>
<summary>Dica 2</summary>

Template strings deixam a saída fácil: crases e `${ }`. Veja [primeiros passos](https://estudos.unidunedev.workers.dev/javascript/primeiros-passos).

</details>

## 🎯 Seu primeiro PR aqui

Crie `solucoes/seu-username.js`, teste com:

```bash
python scripts/testar.py linguagens/javascript/desafios/01-ola-node/solucoes/seu-username.js
```

E abra o Pull Request!
