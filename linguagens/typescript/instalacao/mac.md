# Preparando o TypeScript no Mac

> ⏱️ 10 minutos. O TypeScript roda em cima do Node.js: instale o Node (22.6 ou mais novo) e pronto.

## Já tenho?

```bash
node --version
```

Apareceu `v22.x.x` ou maior? Já está pronto. Se for menor que 22, atualize (para rodar `.ts` direto, é preciso o 22.6 ou mais novo).

## Caminho A: pelo site

1. Acesse **https://nodejs.org** e baixe a versão **LTS** (o instalador `.pkg`).
2. Abra e siga os passos.

## Caminho B: pelo Homebrew (recomendado se você já usa)

```bash
brew install node
```

## Testando

Feche e abra o Terminal e rode:

```bash
node --version
npm --version
```

Crie o arquivo `ola.ts`:

```typescript
const nome: string = "mundo";
console.log(`Ola, ${nome}!`);
```

E execute (no Node 22.6 a 23.5, acrescente `--experimental-strip-types` antes do nome do arquivo):

```bash
node ola.ts
```

## O compilador (para conferir os tipos)

Você não precisa instalar nada a mais: o `npx` baixa o TypeScript na hora.

```bash
npx -p typescript tsc --strict --noEmit ola.ts
```

Sem nenhuma mensagem? Os tipos estão certos. Em projetos, instale como dependência: `npm install --save-dev typescript`.

## VS Code

O VS Code já vem com o TypeScript embutido: passe o mouse sobre uma variável para ver o tipo dela. Vale instalar as extensões **ESLint** e **Prettier**.

## Deu errado?

| Problema | Solução |
|---|---|
| `command not found: node` | Feche e abra o Terminal. Com Homebrew, rode `brew doctor` |
| Erro de permissão no `npm install -g` | Não use `sudo`. Prefira instalar o Node pelo Homebrew ou pelo `nvm` |
