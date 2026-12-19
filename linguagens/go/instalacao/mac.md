# Instalando o Go no Mac

> ⏱️ 10 minutos.

## Já tenho?

```bash
go version
```

Apareceu `go version go1.2x...`? Já está instalado.

## Caminho A: pelo site

1. Acesse **https://go.dev/dl** e baixe o instalador **macOS (.pkg)** (Apple para Macs com M1, M2...; Intel para os mais antigos).
2. Abra e siga os passos.

## Caminho B: pelo Homebrew

```bash
brew install go
```

## Testando

Feche e abra o Terminal e rode:

```bash
go version
```

Crie o arquivo `ola.go`:

```go
package main

import "fmt"

func main() {
	fmt.Println("Ola, mundo!")
}
```

E execute:

```bash
go run ola.go
```

## VS Code

Instale a extensão **Go** (da equipe Go do Google). Na primeira vez, ela oferece instalar ferramentas extras (como o `gopls`): aceite.

## Deu errado?

| Problema | Solução |
|---|---|
| `command not found: go` | Feche e abra o Terminal. Confira se `/usr/local/go/bin` está no PATH |
