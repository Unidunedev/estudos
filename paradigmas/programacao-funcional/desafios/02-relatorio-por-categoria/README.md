# 02 · Relatório por categoria

> Nível: ⭐⭐⭐ · Assuntos: `reduce`, agrupamento, ordenação com desempate · Criado por: @clehdev · Qualquer linguagem suportada

## Enunciado

Fim do dia na cafeteria. O dono quer saber **quanto cada categoria faturou** e qual foi a campeã.

Este é o exercício clássico de `reduce`: o acumulador não é um número, é um **mapa** (dicionário) sendo montado item por item.

## Entrada

- Linha 1: `N`, a quantidade de vendas.
- Próximas `N` linhas: `produto categoria quantidade preco`
  - sem espaço e sem acento; `quantidade` inteira; `preco` com duas casas decimais e ponto.

O faturamento de cada venda é `quantidade * preco`. A mesma categoria aparece em várias linhas — some todas.

## Saída

Uma linha por categoria, no formato `categoria: total` com **duas casas decimais**, ordenadas do **maior faturamento para o menor**. Em caso de empate, **ordem alfabética** da categoria.

Depois de todas, uma última linha com a campeã:

```
Campea: <categoria com maior faturamento>
```

No empate, a campeã é a primeira em ordem alfabética.

## Exemplo

Entrada:

```
5
cafe bebida 2 5.50
cha bebida 1 4.90
bolo doce 3 12.90
pao salgado 4 3.20
suco bebida 2 7.00
```

Saída:

```
doce: 38.70
bebida: 29.90
salgado: 12.80
Campea: doce
```

## O desafio dentro do desafio

Resolva o agrupamento com **`reduce`** (ou `fold`), começando de um mapa vazio:

```python
totais = reduce(
    lambda acumulado, venda: {**acumulado, venda.categoria: acumulado.get(venda.categoria, 0) + venda.total},
    vendas,
    {},
)
```

Repare que cada passo devolve um **mapa novo** em vez de alterar o anterior — é a imutabilidade da aula 2 em ação. (Em lista grande isso custa caro; aqui é para treinar o conceito, e a própria aula explica quando abrir exceção.)

## Dicas

<details>
<summary>Ordenar por dois critérios</summary>

Quase toda linguagem permite ordenar por uma tupla ou por um comparador com dois níveis. Em Python:

```python
sorted(totais.items(), key=lambda par: (-par[1], par[0]))
```

O sinal de menos inverte o primeiro critério (total, do maior para o menor) e o segundo fica crescente (nome).

</details>

<details>
<summary>A campeã sai de graça</summary>

Depois de ordenar, a campeã é o **primeiro** item da lista. Não precisa de outra varredura — e, se precisasse, seria um `reduce` de novo.

</details>

## Como enviar

1. Crie `solucoes/seu-usuario.<extensão>` nesta pasta.
2. Teste: `python3 scripts/testar.py paradigmas/programacao-funcional/desafios/02-relatorio-por-categoria/solucoes/seu-usuario.py`
3. No PR, cole a sua função de agrupamento e diga se ela é pura (recebe, devolve, não altera nada de fora).

---

[⬅️ Desafios de Programação funcional](../README.md)
