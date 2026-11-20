# 🥤 Sobre o JavaScript

> Leitura rápida para entender **o que é**, **onde se usa** e **o que os cursos raramente contam**.

## Em uma frase

JavaScript é uma linguagem **interpretada** (com compilação na hora, *JIT*), de **tipagem dinâmica e fraca**, criada para dar vida às páginas web. Hoje roda no navegador, no servidor e em apps, e é a linguagem mais usada do mundo segundo as pesquisas com desenvolvedores.

## Um pouco de história

- Criada por **Brendan Eich**, na Netscape, em **1995**, em cerca de **10 dias**.
- O nome é marketing: Java estava na moda. As duas linguagens são **bem diferentes**.
- O padrão oficial se chama **ECMAScript**. A versão de **2015 (ES6)** mudou tudo: `let`, `const`, arrow functions, classes, módulos e Promises. Tutorial que só usa `var` e `function` para tudo é antigo.
- Em **2009** nasceu o **Node.js**, que levou o JavaScript para fora do navegador.

## Como o JavaScript roda

| Onde | Quem executa |
|---|---|
| Navegador | O motor do navegador (V8 no Chrome e no Edge, SpiderMonkey no Firefox) |
| Servidor e terminal | **Node.js** (usa o V8), ou alternativas como Deno e Bun |

```bash
node programa.js
```

## Onde o JavaScript é mais usado

| Área | Para quê | Ferramentas famosas |
|---|---|---|
| **Front-end** | Sites e sistemas web interativos | **React**, Vue, Angular, Svelte, Next.js |
| **Back-end** | APIs e servidores | Node.js, **Express**, NestJS, Fastify |
| **Mobile** | Apps Android e iOS | React Native, Expo |
| **Desktop** | Programas de computador | Electron (o VS Code e o Discord são feitos com ele) |
| **Ferramentas** | Build, testes, automação | Vite, Jest, Vitest, Playwright |

### Trilhas onde ele aparece

| Trilha | Peso do JavaScript |
|---|---|
| Front-end | ⭐⭐⭐ Obrigatório |
| Back-end | ⭐⭐ Muito usado (Node.js) |
| Mobile | ⭐⭐ React Native |
| QA / Testes | ⭐⭐ Testes de interface (Playwright, Cypress) |
| Dados / IA | ⭐ Pouco usado |

## O que os cursos raramente contam

1. **Hoje, quase todo projeto profissional usa TypeScript.** Aprenda JavaScript primeiro (é a base) e passe para a [pasta de TypeScript](../typescript/) logo depois.
2. **Use sempre `===`.** O `==` converte tipos e faz `0 == ""` dar `true`.
3. **`0.1 + 0.2` não dá `0.3`.** Acontece em quase toda linguagem. Para dinheiro, trabalhe com centavos inteiros.
4. **O `npm` é o maior repositório de pacotes do mundo**, e isso tem um lado ruim: pacotes abandonados ou maliciosos. Confira downloads, data da última versão e quem mantém antes de instalar.
5. **Saber o DOM vale ouro.** React e companhia escondem o DOM, mas todo bug estranho de interface acaba nele.

## Ecossistema

| | |
|---|---|
| **Gerenciador de pacotes** | `npm` (também `pnpm` e `yarn`) |
| **Arquivo de dependências** | `package.json` |
| **Testes** | Vitest, Jest |
| **Formatador e lint** | Prettier, ESLint |
| **Documentação** | https://developer.mozilla.org/pt-BR/docs/Web/JavaScript (MDN, com boa parte em português) |

---

[⬅️ JavaScript](README.md)
