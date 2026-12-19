# 🥤 Sobre o TypeScript

> Leitura rápida para entender **o que é**, **onde se usa** e **o que os cursos raramente contam**.

## Em uma frase

TypeScript é um **superconjunto do JavaScript** com **tipagem estática** e opcional: todo JavaScript válido é TypeScript válido, e os tipos são conferidos antes de rodar e apagados na hora de gerar o JavaScript.

## Um pouco de história

- Criado pela **Microsoft** em **2012**, com Anders Hejlsberg (o mesmo criador do C#) na liderança.
- Cresceu junto com os projetos grandes de front-end: Angular adotou em 2016, e hoje React, Vue e Node.js têm suporte completo.
- Em **2025**, o Node.js passou a rodar arquivos `.ts` direto, apagando os tipos, sem configurar nada.

## Como o TypeScript roda

```
programa.ts  →  tsc (confere os tipos)  →  programa.js  →  navegador ou Node.js
```

Nos projetos com **Vite**, Next.js ou similares, você quase nunca roda o `tsc` na mão: a ferramenta converte, e o `tsc --noEmit` fica só para conferir os tipos.

## Onde o TypeScript é mais usado

| Área | Para quê | Ferramentas famosas |
|---|---|---|
| **Front-end** | Sistemas web grandes | React, Angular (é TypeScript por padrão), Vue, Next.js |
| **Back-end** | APIs com Node.js | NestJS, Express, Fastify, Prisma |
| **Mobile** | Apps | React Native, Ionic |
| **Bibliotecas** | Publicar pacotes com tipos | quase toda biblioteca popular do npm |

### Trilhas onde ele aparece

| Trilha | Peso do TypeScript |
|---|---|
| Front-end | ⭐⭐⭐ Praticamente obrigatório nas vagas |
| Back-end | ⭐⭐ Node.js profissional |
| Mobile | ⭐⭐ React Native |
| QA / Testes | ⭐⭐ Playwright e Cypress com TypeScript |

## O que os cursos raramente contam

1. **Os tipos somem quando roda.** Se a API mandar um dado diferente do que você tipou, o TypeScript não percebe. Para conferir dados de fora, os projetos usam validação (como a **Zod**).
2. **`any` desliga o TypeScript.** Prefira `unknown` e confira o tipo antes de usar. A IA adora "resolver" erro com `any`: não aceite.
3. **Deixe `strict: true` desde o primeiro dia.** Sem ele, `null` e `undefined` passam em qualquer lugar.
4. **Não precisa anotar tudo.** A inferência descobre o tipo de quase toda variável. Anote os parâmetros de funções e o que vem de fora.
5. **Erro de TypeScript é um amigo chato.** As mensagens são longas, mas a primeira linha quase sempre já diz o problema.

## Ecossistema

| | |
|---|---|
| **Compilador** | `tsc` (pacote `typescript` no npm) |
| **Configuração** | `tsconfig.json` |
| **Tipos de bibliotecas** | pacotes `@types/...` (DefinitelyTyped) |
| **Testes** | Vitest, Jest |
| **Documentação oficial** | https://www.typescriptlang.org/docs/ |
| **Testar no navegador** | https://www.typescriptlang.org/play |

---

[⬅️ TypeScript](README.md)
