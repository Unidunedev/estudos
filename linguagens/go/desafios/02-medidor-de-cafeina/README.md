# 02 · Medidor de cafeína

> Nível: ⭐⭐ · Assuntos: `bufio`, maps, "comma ok", `strings` · Criado por: @clehdev

## Enunciado

Semana de entrega, e o time anda virando a noite. ⚡ Leia as bebidas que uma pessoa tomou no dia e some a cafeína.

| Bebida | Cafeína |
|---|---|
| `cafe` | 95 mg |
| `energetico` | 80 mg |
| `cha` | 40 mg |
| `refrigerante` | 35 mg |
| `agua` | 0 mg |

As bebidas podem vir com espaços sobrando e letras maiúsculas (`  Cafe ` é `cafe`).

## Entrada

Uma bebida por linha, até `FIM` (em qualquer combinação de maiúsculas e minúsculas). Linhas vazias devem ser ignoradas.

## Saída

Para cada bebida, na ordem em que apareceu e com o nome em minúsculas:

```
bebida: X mg
```

Se a bebida não estiver na tabela: `bebida: desconhecida` (e ela não soma nada).

No fim, `Total: X mg`. Se o total passar de **400 mg**, mostre também:

```
Passou do limite! Hoje e dia de agua.
```

## Exemplo

Entrada:
```
energetico
energetico
cafe
cafe
energetico
FIM
```

Saída:
```
energetico: 80 mg
energetico: 80 mg
cafe: 95 mg
cafe: 95 mg
energetico: 80 mg
Total: 430 mg
Passou do limite! Hoje e dia de agua.
```

## 💡 Dicas

<details>
<summary>Dica 1: lendo linhas</summary>

```go
leitor := bufio.NewScanner(os.Stdin)
for leitor.Scan() {
	bebida := strings.ToLower(strings.TrimSpace(leitor.Text()))
	// ...
}
```

</details>

<details>
<summary>Dica 2: a tabela</summary>

Um `map[string]int` guarda a cafeína de cada bebida. Para saber se a bebida existe na tabela, use o "comma ok": `mg, existe := cafeina[bebida]`. Veja [slices e maps](https://estudos.unidunedev.workers.dev/go/slices-e-maps).

</details>
