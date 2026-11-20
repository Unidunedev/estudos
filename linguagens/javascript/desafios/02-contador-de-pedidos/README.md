# 02 · Contador de pedidos

> Nível: ⭐⭐ · Assuntos: laços, strings, objetos, ordenação · Criado por: @clehdev

## Enunciado

O caixa da cafeteria anotou cada bebida pedida, uma por linha. Conte **quantas vezes** cada bebida foi pedida.

Os atendentes digitam de qualquer jeito: `Cafe`, `  cafe ` e `CAFE` são a **mesma** bebida.

## Entrada

Uma bebida por linha, até a palavra `FIM` (também em qualquer combinação de maiúsculas e minúsculas). Linhas vazias devem ser ignoradas.

## Saída

Uma linha por bebida, em **ordem alfabética**, com o nome em minúsculas:

```
bebida: quantidade
```

Se não houver nenhum pedido, não mostre nada.

## Exemplo

Entrada:
```
cafe
cha
Cafe
suco
  CAFE
FIM
```

Saída:
```
cafe: 3
cha: 1
suco: 1
```

## 💡 Dicas

<details>
<summary>Dica 1</summary>

Limpe cada linha antes de qualquer coisa: `linha.trim().toLowerCase()`. Veja [strings](https://estudos.unidunedev.workers.dev/javascript/strings).

</details>

<details>
<summary>Dica 2</summary>

Um objeto é ótimo para contar: a chave é a bebida e o valor é a quantidade. O operador `??` ajuda na primeira vez que a bebida aparece. Veja [arrays e objetos](https://estudos.unidunedev.workers.dev/javascript/arrays-e-objetos).

</details>

<details>
<summary>Dica 3</summary>

`Object.keys(objeto)` devolve as chaves num array, e o array tem o método `sort()`.

</details>
