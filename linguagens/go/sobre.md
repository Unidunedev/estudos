# ⚡ Sobre o Go

> Leitura rápida para entender **o que é**, **onde se usa** e **o que os cursos raramente contam**.

## Em uma frase

Go (ou Golang) é uma linguagem **compilada**, de **tipagem estática**, com **coletor de lixo** e **concorrência embutida**, feita para ser simples de ler e rápida de compilar.

## Um pouco de história

- Criada no **Google** em **2007** por **Robert Griesemer, Rob Pike e Ken Thompson** (um dos criadores do Unix e do C), e lançada em **2009**.
- A motivação: programas gigantes em C++ que levavam muito tempo para compilar e eram difíceis de manter.
- A versão **1.0** (2012) veio com uma promessa de compatibilidade que vale até hoje: código Go antigo continua compilando. Os **generics** chegaram em 2022 (Go 1.18).
- O mascote é o **Gopher**, um esquilo-da-terra azul.

## Como o Go roda

```
programa.go  →  go build  →  um único executável (sem precisar instalar nada para rodar)
```

Dá até para compilar para outro sistema: `GOOS=linux go build` gera um executável de Linux a partir do Windows.

## Onde o Go é mais usado

| Área | Para quê | Ferramentas famosas |
|---|---|---|
| **Back-end** | APIs rápidas e microsserviços | `net/http` (já vem na linguagem), Gin, Echo, Fiber |
| **Infraestrutura e nuvem** | Contêineres, orquestração, observabilidade | **Docker**, **Kubernetes**, Terraform, Prometheus |
| **Linha de comando** | Ferramentas de terminal | GitHub CLI (`gh`), Hugo, cobra |
| **Redes e sistemas distribuídos** | Proxies, bancos de dados | Caddy, CockroachDB, etcd |

### Trilhas onde ele aparece

| Trilha | Peso do Go |
|---|---|
| Back-end | ⭐⭐⭐ Muito valorizado em empresas de tecnologia e fintechs |
| DevOps / Cloud | ⭐⭐⭐ É a língua da infraestrutura moderna |
| Cibersegurança | ⭐⭐ Muitas ferramentas de segurança são escritas em Go |
| Front-end e Mobile | ⭐ Quase não aparece |

## O que os cursos raramente contam

1. **A simplicidade é proposital.** Sem classes, sem herança, sem exceções, um laço só. No começo parece que falta coisa; depois você percebe que todo código Go tem a mesma cara, e isso facilita muito ler o código dos outros.
2. **`if err != nil` vai aparecer o tempo todo.** É o jeito Go de tratar erros: no lugar exato onde aconteceram.
3. **O `gofmt` acaba com as brigas de estilo.** Todo código Go é formatado igual. Configure o editor para formatar ao salvar.
4. **Concorrência é fácil de começar e difícil de acertar.** Goroutines são baratas, mas *race conditions* são traiçoeiras. Use `go test -race`.
5. **A biblioteca padrão é enorme.** Servidor HTTP, JSON, criptografia, testes: quase tudo já vem na linguagem. Antes de instalar um pacote, procure em https://pkg.go.dev/std.

## Ecossistema

| | |
|---|---|
| **Gerenciador de pacotes** | `go get` / módulos (`go mod init`) |
| **Arquivo de dependências** | `go.mod` e `go.sum` |
| **Testes** | `go test` (já vem na linguagem) |
| **Formatador** | `gofmt` / `go fmt` |
| **Documentação oficial** | https://go.dev/doc/ |
| **Tutorial interativo** | https://go.dev/tour/ |
| **Testar no navegador** | https://go.dev/play/ |

---

[⬅️ Go](README.md)
