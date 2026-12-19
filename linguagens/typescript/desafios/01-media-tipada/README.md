# 01 · Média tipada

> Nível: ⭐ · Assuntos: tipos, funções tipadas, union de textos · Criado por: @clehdev

## Enunciado

Leia as notas de um aluno e mostre a **média** e a **situação**. Crie uma função `situacao(media: number)` cujo tipo de retorno seja uma **union** com os três textos possíveis.

| Média | Situação |
|---|---|
| 7 ou mais | `Aprovado` |
| de 5 até menos de 7 | `Recuperacao` |
| menos de 5 | `Reprovado` |

## Entrada

- Primeira linha: `N`, a quantidade de notas (de 1 a 20).
- Segunda linha: as `N` notas, separadas por espaço (podem ter casas decimais, com ponto).

## Saída

```
Media: X.XX
Situacao: SITUACAO
```

A média com **duas casas decimais**.

## Exemplos

| Entrada | Saída |
|---|---|
| `3`<br>`7 8 9` | `Media: 8.00`<br>`Situacao: Aprovado` |
| `2`<br>`3 4` | `Media: 3.50`<br>`Situacao: Reprovado` |

## 💡 Dicas

<details>
<summary>Dica 1: lendo números</summary>

```typescript
import { readFileSync } from "node:fs";
const valores: number[] = readFileSync(0, "utf8").trim().split(/\s+/).map(Number);
```

O primeiro valor é o `N`; as notas vêm depois.

</details>

<details>
<summary>Dica 2: o tipo da situação</summary>

`type Situacao = "Aprovado" | "Recuperacao" | "Reprovado";` e a função devolve `Situacao`. Veja [tipos básicos e funções](https://estudos.unidunedev.workers.dev/typescript/tipos-basicos-e-funcoes).

</details>

<details>
<summary>Dica 3</summary>

Antes do PR, confira os tipos: `npx -p typescript tsc --strict --noEmit seu-username.ts`.

</details>
