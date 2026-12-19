# ⚡ Go

> Dono(a) da pasta: @clehdev · Nível: iniciante → concorrência

## O que é

Go é uma linguagem **compilada**, simples e muito rápida, criada no Google. Faz milhares de coisas ao mesmo tempo com facilidade (as *goroutines*) e por isso é a linguagem de ferramentas como **Docker** e **Kubernetes** e de muitos back-ends. No Café de Estudos ela é o energético: leve, rápida e aguenta o tranco. Leia o **[sobre o Go](sobre.md)**.

## Antes de começar

- [ ] Ler os [fundamentos](../../fundamentos/)
- [ ] Ter feito (ou estar fazendo) a [lógica de programação](../../disciplinas/logica/)
- [ ] Instalar: [Windows](instalacao/windows.md) · [Mac](instalacao/mac.md)

## Roteiro

O material fica no **[Café de Estudos](https://estudos.unidunedev.workers.dev/go)**, com exemplos que abrem direto no Go Playground. Aqui ficam os desafios com correção automática.

| # | Assunto | Material | Desafios |
|---|---|---|---|
| 1 | `package main`, `:=`, tipos e `Printf` | [01 · Primeiros passos](https://estudos.unidunedev.workers.dev/go/primeiros-passos) | [01 · Olá, Go](desafios/01-ola-go/) |
| 2 | `if`, `switch` e o único laço: `for` | [02 · Decisões e repetições](https://estudos.unidunedev.workers.dev/go/decisoes-e-repeticoes) | [02 · Medidor de cafeína](desafios/02-medidor-de-cafeina/) |
| 3 | Slices, maps e o "comma ok" | [03 · Slices e maps](https://estudos.unidunedev.workers.dev/go/slices-e-maps) | [02 · Medidor de cafeína](desafios/02-medidor-de-cafeina/) |
| 4 | O pacote `strings`, bytes × runes e `strconv` | [04 · Strings](https://estudos.unidunedev.workers.dev/go/strings) | Os de [lógica](../../disciplinas/logica/) (em Go!) |
| 5 | Vários retornos e `if err != nil` | [05 · Funções e erros](https://estudos.unidunedev.workers.dev/go/funcoes-e-erros) | [Lógica 06 · Fatorial](../../disciplinas/logica/desafios/06-fatorial/) |
| 6 | Structs, métodos e interfaces | [06 · Structs e interfaces](https://estudos.unidunedev.workers.dev/go/structs-e-interfaces) | ⏳ quer criar um? |
| 7 | Goroutines e channels | [07 · Goroutines e channels](https://estudos.unidunedev.workers.dev/go/goroutines-e-channels) | ⏳ quer criar um? |

## Como rodar

```bash
go run programa.go                          # compila e roda
go build -o programa programa.go && ./programa   # gera o executável
```

## Nos desafios

- O arquivo se chama `seu-username.go`, com `package main` e `func main()`.
- Para ler números separados por espaço ou linha, `fmt.Scan(&variavel)` resolve. Para ler **linhas inteiras**, use o `bufio.Scanner`:

```go
leitor := bufio.NewScanner(os.Stdin)
for leitor.Scan() {
	linha := strings.TrimSpace(leitor.Text())
}
```

- Lembre: variáveis e imports sem uso **não compilam**. Rode `gofmt -w seu-username.go` antes de enviar.

## Quer mais treino?

A trilha de Go do **[Exercism](https://exercism.org/tracks/go)** é gratuita, roda no navegador e tem mentoria voluntária. Resolva sem IA e compare depois.

---

[⬅️ Início](../../README.md)
