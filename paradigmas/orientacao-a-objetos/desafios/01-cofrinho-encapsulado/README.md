# 01 · Cofrinho encapsulado

> Nível: ⭐⭐ · Assuntos: classe, encapsulamento, métodos que validam · Criado por: @clehdev · Qualquer linguagem suportada

## Enunciado

Crie um **cofrinho** em que o saldo **só muda pelos métodos** (nada de mexer no atributo de fora). O cofrinho tem um dono, uma **meta** e um saldo que começa em zero.

- `guardar(valor)`: soma ao saldo. Valor zero ou negativo é recusado.
- `tirar(valor)`: subtrai do saldo, mas nunca deixa ficar negativo. Valor zero ou negativo é recusado.
- Na **primeira vez** que o saldo chegar à meta (ou passar dela) depois de um `guardar`, o cofrinho comemora. Só uma vez.

## Entrada

- Linha 1: o nome do dono.
- Linha 2: a meta (inteiro).
- Depois, um comando por linha, até `FIM`:
  - `GUARDAR valor`
  - `TIRAR valor`
  - `SALDO`

## Saída

| Situação | Mensagem |
|---|---|
| Guardou | `Guardado: X` |
| Bateu a meta pela primeira vez (logo depois do `Guardado`) | `Meta de M alcancada!` |
| Tirou | `Retirado: X` |
| Tentou tirar mais do que tem | `Saldo insuficiente` |
| Valor zero ou negativo | `Valor invalido` |
| `SALDO` | `Saldo: X` |

E, no final: `Dono: saldo final X`

## Exemplo

Entrada:
```
Ana
100
GUARDAR 50
GUARDAR 60
TIRAR 30
SALDO
FIM
```

Saída:
```
Guardado: 50
Guardado: 60
Meta de 100 alcancada!
Retirado: 30
Saldo: 80
Ana: saldo final 80
```

## 💡 Dicas

<details>
<summary>Dica 1</summary>

Faça os métodos **devolverem** se deu certo (verdadeiro ou falso, ou uma mensagem) e deixe o `print` fora da classe. Assim o cofrinho não depende do terminal. Veja [encapsulamento](https://estudos.unidunedev.workers.dev/poo/encapsulamento).

</details>

<details>
<summary>Dica 2: cada linguagem esconde de um jeito</summary>

`private` em Java e TypeScript, `_saldo` em Python e Dart, `#saldo` em JavaScript, letra minúscula em Go (e o arquivo é o pacote). Em C, `struct` e funções que recebem um ponteiro para ela.

</details>
