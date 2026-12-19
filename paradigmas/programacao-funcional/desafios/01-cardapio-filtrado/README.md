# 01 · Cardápio filtrado

> Nível: ⭐⭐ · Assuntos: `filter`, `map`, `sort`, soma sem laço · Criado por: @clehdev · Qualquer linguagem suportada

## Enunciado

O cliente chegou com duas exigências: quer algo da **bebida** e não quer gastar mais que **R$ 6,00** em cada item. Monte a lista para ele.

A ideia aqui não é só acertar a saída: é escrever a solução **sem alterar nada** — selecionando, transformando e somando, em vez de acumular numa variável a cada volta do laço.

## Entrada

- Linha 1: `N`, a quantidade de itens do cardápio.
- Próximas `N` linhas: `nome preco categoria`
  - sem espaço e sem acento; `preco` com duas casas decimais e ponto.
- Última linha: `categoria precoMaximo` — o filtro do cliente.

## Saída

Os nomes dos itens que **são da categoria** e custam **até** o preço máximo (o valor exato entra), em **MAIÚSCULAS**, em ordem alfabética, um por linha. Depois, a soma dos preços escolhidos:

```
Total: <soma com duas casas decimais>
```

Se nenhum item passar no filtro, imprima apenas:

```
Nenhum item
```

## Exemplo

Entrada:

```
5
cafe 5.50 bebida
cha 4.90 bebida
bolo 12.90 doce
pao 3.20 salgado
suco 7.00 bebida
bebida 6.00
```

Saída:

```
CAFE
CHA
Total: 10.40
```

## O desafio dentro do desafio

Qualquer um resolve isso com um `for` e um `if`. A proposta é outra:

- **selecionar** com `filter` (ou compreensão com condição);
- **transformar** com `map` (ou compreensão);
- **somar** com `reduce`, `sum`, `fold` ou equivalente;
- **sem** variável acumuladora alterada dentro do laço;
- **sem** alterar a lista original.

No Go, onde o laço é o idiomático, escreva o laço — mas mantenha a função **pura**: ela recebe a lista e devolve o resultado, sem mexer em nada de fora.

## Dicas

<details>
<summary>A ordem das operações</summary>

Filtrar primeiro, depois ordenar, depois transformar para maiúsculas. Se você transformar antes de ordenar, a ordem continua certa — mas filtrar antes evita trabalho à toa.

</details>

<details>
<summary>O caso de borda</summary>

Um dos testes usa o preço **exatamente igual** ao máximo. "Até R$ 7,00" inclui R$ 7,00: é `<=`, não `<`. É o teste do limite da trilha de testes.

</details>

## Como enviar

1. Crie `solucoes/seu-usuario.<extensão>` nesta pasta.
2. Teste: `python3 scripts/testar.py paradigmas/programacao-funcional/desafios/01-cardapio-filtrado/solucoes/seu-usuario.py`
3. No PR, diga quais funções você usou no lugar do laço.

---

[⬅️ Desafios de Programação funcional](../README.md)
