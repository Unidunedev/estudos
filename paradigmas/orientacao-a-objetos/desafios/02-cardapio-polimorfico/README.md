# 02 · Cardápio polimórfico

> Nível: ⭐⭐⭐ · Assuntos: herança ou interfaces, polimorfismo · Criado por: @clehdev · Qualquer linguagem suportada

## Enunciado

Cada bebida calcula o **próprio preço** de um jeito. Modele isso com uma classe (ou interface) `Bebida` e uma classe para cada tipo, sem um `if` gigante perguntando o tipo na hora de calcular.

| Bebida | P | M | G | Observação |
|---|---|---|---|---|
| `cafe` | 5 | 7 | 9 | |
| `cha` | 6 | 6 | 6 | vem num bule, então o tamanho não muda o preço |
| `smoothie` | 10 | 12 | 14 | |

O nome da bebida pode vir em maiúsculas ou minúsculas.

## Entrada

Um pedido por linha, no formato `bebida TAMANHO` (o tamanho é sempre `P`, `M` ou `G`), até `FIM`.

## Saída

Uma linha por pedido:

```
Nome T: R$ X.XX
```

Com o nome assim: `Cafe`, `Cha` ou `Smoothie`. O chá ganha um aviso no fim da linha: ` (bule para a mesa)`.

Bebida que não existe: `Bebida desconhecida: nome` (em minúsculas, e não entra no total).

No final: `Total: R$ X.XX`.

## Exemplo

Entrada:
```
cafe M
cha P
smoothie G
FIM
```

Saída:
```
Cafe M: R$ 7.00
Cha P: R$ 6.00 (bule para a mesa)
Smoothie G: R$ 14.00
Total: R$ 27.00
```

## 💡 Dicas

<details>
<summary>Dica 1</summary>

Um único lugar (uma função "fábrica") pode transformar o texto `cafe` no objeto certo. Depois disso, ninguém mais pergunta o tipo: é só chamar `bebida.preco(tamanho)` e `bebida.descricao(tamanho)`. Veja [polimorfismo e abstração](https://estudos.unidunedev.workers.dev/poo/polimorfismo-e-abstracao).

</details>

<details>
<summary>Dica 2</summary>

O aviso do chá é comportamento do chá: ele pode sobrescrever o método que monta a linha.

</details>

<details>
<summary>Dica 3: e em Go?</summary>

Uma `interface` com os métodos `Preco(tamanho string) int` e `Nome() string`, e um `struct` para cada bebida.

</details>
