# Preparando o TypeScript no Windows

> ⏱️ 10 minutos. O TypeScript roda em cima do Node.js: instale o Node (22.6 ou mais novo) e pronto.

## Já tenho?

```powershell
node --version
```

Apareceu `v22.x.x` ou maior? Já está pronto. Se for menor que 22, atualize (para rodar `.ts` direto, é preciso o 22.6 ou mais novo).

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

Crie o arquivo `ola.ts`:

```typescript
const nome: string = "mundo";
console.log(`Ola, ${nome}!`);
```

E execute (no Node 22.6 a 23.5, acrescente `--experimental-strip-types` antes do nome do arquivo):

```powershell
node ola.ts
```

## O compilador (para conferir os tipos)

Você não precisa instalar nada a mais: o `npx` baixa o TypeScript na hora.

```powershell
npx -p typescript tsc --strict --noEmit ola.ts
```

Sem nenhuma mensagem? Os tipos estão certos. Em projetos, instale como dependência: `npm install --save-dev typescript`.

## VS Code

O VS Code já vem com o TypeScript embutido: passe o mouse sobre uma variável para ver o tipo dela. Vale instalar as extensões **ESLint** e **Prettier**.

## Deu errado?

| Problema | Solução |
|---|---|
| `node` não é reconhecido | Feche e abra o terminal (ou o VS Code inteiro). Se continuar, reinstale |
| `npm` dá erro de "execução de scripts desabilitada" | No PowerShell: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
