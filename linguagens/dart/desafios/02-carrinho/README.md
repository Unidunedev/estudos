# 02 · Carrinho

> Nível: ⭐⭐ · Assuntos: listas, `split`, `fold`, classes · Criado por: @clehdev

## Enunciado

O app do smoothie recebe os itens do carrinho, um por linha. Mostre a **quantidade total de itens**, o **valor total** e o **item mais caro** (o de maior preço unitário).

Se quiser praticar classes, crie uma `class Item` com `nome`, `preco` e `quantidade` e um getter `subtotal`.

## Entrada

Um item por linha, no formato `nome;preco;quantidade`, até a linha `FIM`. O preço usa ponto (`12.5`). O nome pode ter espaços.

## Saída

```
Itens: X
Total: R$ Y.YY
Mais caro: NOME
```

Se o carrinho estiver vazio (só `FIM`), mostre apenas `Carrinho vazio`. Se dois itens empatarem no preço, vale o que apareceu **primeiro**.

## Exemplo

Entrada:
```
Smoothie de manga;12.5;2
Pao de queijo;6;3
FIM
```

Saída:
```
Itens: 5
Total: R$ 43.00
Mais caro: Smoothie de manga
```

## 💡 Dicas

<details>
<summary>Dica 1: lendo até o FIM</summary>

```dart
while (true) {
  final linha = stdin.readLineSync()?.trim();
  if (linha == null || linha == 'FIM') break;
  // ...
}
```

</details>

<details>
<summary>Dica 2</summary>

`linha.split(';')` devolve as três partes. Use `double.parse` no preço e `int.parse` na quantidade. Veja [listas e mapas](https://estudos.unidunedev.workers.dev/dart/listas-e-mapas) para somar com `fold`.

</details>

<details>
<summary>Dica 3</summary>

`toStringAsFixed(2)` deixa o total com duas casas. E lembre do `R\$` dentro do texto.

</details>
