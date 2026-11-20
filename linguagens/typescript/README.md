# 🥤 TypeScript

> Dono(a) da pasta: @clehdev · Nível: depois do JavaScript

## O que é

TypeScript é o **JavaScript com tipos**: o editor e o compilador conferem o código **antes** de rodar e pegam erros como somar texto com número. Depois, ele vira JavaScript normal. É o padrão nos projetos profissionais de front-end e Node.js. No Café de Estudos ele é a cola zero: a mesma bebida, com a tabela nutricional no rótulo. Leia o **[sobre o TypeScript](sobre.md)**.

## Antes de começar

- [ ] Ter feito a [pasta de JavaScript](../javascript/) (pelo menos até funções)
- [ ] Instalar o Node.js 22.6 ou mais novo: [Windows](instalacao/windows.md) · [Mac](instalacao/mac.md)

## Roteiro

O material fica no **[Café de Estudos](https://estudos.unidunedev.workers.dev/typescript)**. Aqui ficam os desafios com correção automática.

| # | Assunto | Material | Desafios |
|---|---|---|---|
| 1 | Anotações de tipo e inferência | [01 · Por que TypeScript?](https://estudos.unidunedev.workers.dev/typescript/por-que-typescript) | [01 · Média tipada](desafios/01-media-tipada/) |
| 2 | Funções tipadas, opcionais e unions | [02 · Tipos básicos e funções](https://estudos.unidunedev.workers.dev/typescript/tipos-basicos-e-funcoes) | [01 · Média tipada](desafios/01-media-tipada/) |
| 3 | `interface`, `type`, `extends` e classes | [03 · Interfaces e types](https://estudos.unidunedev.workers.dev/typescript/interfaces-e-types) | [02 · Pedidos por status](desafios/02-pedidos-por-status/) |
| 4 | Narrowing, `null` e generics | [04 · Generics e narrowing](https://estudos.unidunedev.workers.dev/typescript/generics-e-narrowing) | [02 · Pedidos por status](desafios/02-pedidos-por-status/) |
| 5 | `tsconfig`, `strict` e `any` × `unknown` | [05 · TypeScript no projeto](https://estudos.unidunedev.workers.dev/typescript/typescript-no-projeto) | — |

## Como rodar

Para estudar, o Node.js 22.6+ roda um `.ts` direto, apagando os tipos na hora:

```bash
node programa.ts                               # Node 23.6 ou mais novo
node --experimental-strip-types programa.ts    # Node 22.6 a 23.5
```

Para **conferir os tipos** (o que realmente importa), use o compilador:

```bash
npx -p typescript tsc --strict --noEmit programa.ts
```

## Nos desafios

- O arquivo se chama `seu-username.ts`.
- A correção automática **roda** o código (do jeito acima) e compara a saída. Ela **não confere os tipos**: rode o `tsc` antes de enviar, e quem revisar o PR vai olhar a tipagem.
- Leia a entrada assim:

```typescript
import { readFileSync } from "node:fs";
const linhas: string[] = readFileSync(0, "utf8").split("\n").map((linha) => linha.trim());
```

- Rodando direto pelo Node, `enum` e parâmetros de construtor com `public`/`private` não funcionam. Prefira unions (`"aberto" | "entregue"`) e campos declarados na classe.

## Quer mais treino?

A trilha de TypeScript do **[Exercism](https://exercism.org/tracks/typescript)** é gratuita, roda no navegador e tem mentoria voluntária. Resolva sem IA e compare depois.

---

[⬅️ Início](../../README.md)
