# Instalando o Node.js no Windows

> ⏱️ 10 minutos. O Node.js roda JavaScript fora do navegador e já traz o `npm`.

## Já tenho?

```powershell
node --version
```

Apareceu `v22.x.x` ou maior? Já está pronto. Se for menor que 22, atualize (a pasta de TypeScript precisa do 22.6 ou mais novo).

## Caminho A: pelo site (recomendado)

1. Acesse **https://nodejs.org** e baixe a versão **LTS** (a estável).
2. Abra o instalador e vá clicando em **Next**. Pode deixar as opções padrão.

## Caminho B: pelo terminal (winget)

```powershell
winget install --id OpenJS.NodeJS.LTS -e
```

## Testando

**Feche e abra** o PowerShell e rode:

```powershell
node --version
npm --version
```

Crie o arquivo `ola.js`:

```javascript
console.log("Ola, mundo!");
```

E execute:

```powershell
node ola.js
```

## VS Code

O VS Code já entende JavaScript. Vale instalar as extensões **ESLint** e **Prettier**.

## Deu errado?

| Problema | Solução |
|---|---|
| `node` não é reconhecido | Feche e abra o terminal (ou o VS Code inteiro). Se continuar, reinstale |
| `npm` dá erro de "execução de scripts desabilitada" | No PowerShell: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
