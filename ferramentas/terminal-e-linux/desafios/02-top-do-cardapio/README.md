# 02 · Top do cardápio

> Nível: ⭐⭐⭐ · Assuntos: `awk` com acumulador, ordenação com desempate, `head` · Criado por: @clehdev · Shell (`.sh`)

## Enunciado

A cafeteria exporta as vendas do dia num arquivo simples, uma venda por linha. O dono quer saber **os três produtos que mais saíram** — somando todas as vendas de cada um.

Escreva um script de shell que lê as vendas pela entrada padrão e imprime o pódio.

## Entrada

Uma venda por linha, com dois campos separados por espaço:

```
produto quantidade
```

O nome do produto não tem espaço nem acento. A quantidade é um número inteiro positivo. O **mesmo produto pode aparecer em várias linhas** — some todas.

## Saída

Até três linhas, no formato `produto: total`, da maior soma para a menor:

```
cafe: 7
bolo: 5
pao: 2
```

Regras de ordenação:

- Primeiro pelo **total**, do maior para o menor.
- Em caso de empate, por **ordem alfabética** do nome.
- Se existirem menos de três produtos, mostre todos os que existirem.

## Exemplo

Entrada:

```
cafe 3
pao 2
cafe 4
bolo 5
suco 1
```

Saída:

```
cafe: 7
bolo: 5
pao: 2
```

Repare: o café aparece duas vezes (3 + 4 = 7), e o suco ficou de fora do pódio.

## Regras

- A solução é um arquivo `.sh`, rodado com **bash**.
- A entrada vem pela entrada padrão; nada de pedir dados ao usuário.
- Resolva **sem IA** na primeira tentativa.

## Dicas

<details>
<summary>Somar por produto</summary>

O `awk` tem vetores associativos (dicionários) embutidos:

```bash
awk '{ total[$1] += $2 } END { for (p in total) print total[p], p }'
```

O bloco `END` roda depois de ler tudo. A ordem da varredura do `for` **não é garantida** — por isso o `sort` depois é obrigatório.

</details>

<details>
<summary>O desempate</summary>

Imprima o total **antes** do nome para o `sort` conseguir ordenar pelos dois critérios:

```bash
sort -k1,1nr -k2,2
```

Depois inverta para o formato pedido com outro `awk`.

</details>

## Como enviar

1. Crie `solucoes/seu-usuario.sh` nesta pasta.
2. Teste: `python3 scripts/testar.py ferramentas/terminal-e-linux/desafios/02-top-do-cardapio/solucoes/seu-usuario.sh`
3. Abra o Pull Request.

---

[⬅️ Desafios de Terminal](../README.md)
