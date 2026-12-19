# 01 · Olá, Go

> Nível: ⭐ · Assuntos: `fmt.Scan`, `for`, conversão de tipos, `Printf` · Criado por: @clehdev

## Enunciado

Leia `N` números inteiros e mostre a **soma** e a **média** deles.

## Entrada

- Primeira linha: `N` (de 1 a 100).
- Segunda linha: os `N` números inteiros, separados por espaço.

## Saída

```
Soma: X
Media: Y.YY
```

A média com **duas casas decimais**.

## Exemplos

| Entrada | Saída |
|---|---|
| `3`<br>`1 2 3` | `Soma: 6`<br>`Media: 2.00` |
| `4`<br>`10 20 30 41` | `Soma: 101`<br>`Media: 25.25` |

## 💡 Dicas

<details>
<summary>Dica 1: lendo números</summary>

`fmt.Scan(&n)` lê o próximo número da entrada, esteja ele na mesma linha ou na próxima. Use dentro de um `for` para ler os `N` valores.

</details>

<details>
<summary>Dica 2: a média</summary>

`soma / n` entre dois `int` corta os decimais. Converta antes: `float64(soma) / float64(n)`. Veja [primeiros passos](https://estudos.unidunedev.workers.dev/go/primeiros-passos).

</details>

## 🎯 Seu primeiro PR aqui

Crie `solucoes/seu-username.go`, teste com:

```bash
python scripts/testar.py linguagens/go/desafios/01-ola-go/solucoes/seu-username.go
```

E abra o Pull Request!
