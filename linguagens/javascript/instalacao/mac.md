# Instalando o Node.js no Mac

> ⏱️ 10 minutos. O Node.js roda JavaScript fora do navegador e já traz o `npm`.

## Já tenho?

```bash
node --version
```

Apareceu `v22.x.x` ou maior? Já está pronto. Se for menor que 22, atualize (a pasta de TypeScript precisa do 22.6 ou mais novo).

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

Crie o arquivo `ola.js`:

```javascript
console.log("Ola, mundo!");
```

E execute:

```bash
node ola.js
```

## VS Code

O VS Code já entende JavaScript. Vale instalar as extensões **ESLint** e **Prettier**.

## Deu errado?

| Problema | Solução |
|---|---|
| `command not found: node` | Feche e abra o Terminal. Com Homebrew, rode `brew doctor` |
| Erro de permissão no `npm install -g` | Não use `sudo`. Prefira instalar o Node pelo Homebrew ou pelo `nvm` |
