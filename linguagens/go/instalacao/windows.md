# Instalando o Go no Windows

> ⏱️ 10 minutos.

## Já tenho?

```powershell
go version
```

Apareceu `go version go1.2x...`? Já está instalado.

## Caminho A: pelo site (recomendado)

1. Acesse **https://go.dev/dl** e baixe o instalador **Windows (.msi)**.
2. Abra e vá clicando em **Next**. Ele já configura o PATH.

## Caminho B: pelo terminal (winget)

```powershell
winget install --id GoLang.Go -e
```

## Testando

**Feche e abra** o PowerShell e rode:

```powershell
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

```powershell
go run ola.go
```

## VS Code

Instale a extensão **Go** (da equipe Go do Google). Na primeira vez, ela oferece instalar ferramentas extras (como o `gopls`): aceite.

## Deu errado?

| Problema | Solução |
|---|---|
| `go` não é reconhecido | Feche e abra o terminal (ou o VS Code inteiro). Se continuar, reinstale pelo `.msi` |
| O antivírus reclama do executável gerado | Acontece às vezes com executáveis novos. Rode com `go run`, que não deixa o arquivo na pasta |
