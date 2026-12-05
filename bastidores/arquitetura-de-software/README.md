# 🧑‍🍳 Arquitetura de software

> Dono(a) da pasta: @clehdev · No Café de Estudos: **A brigada de cozinha**

## O que é

Arquitetura é o conjunto de decisões **difíceis de mudar depois**. Não é diagrama bonito nem nome de padrão: é escolher onde cada coisa mora, quem pode falar com quem e o que você aceita perder em troca do que ganha.

Esta trilha mostra acoplamento e coesão de verdade, as camadas e as fronteiras (incluindo Clean e Hexagonal sem misticismo), monolito contra serviços com os números reais, cache e consistência, e como registrar uma decisão para o time de daqui a dois anos entender.

## O que você vai aprender

- O que é arquitetura: decisões caras de mudar e trade-offs explícitos
- Acoplamento, coesão e a direção das dependências
- Camadas e fronteiras: MVC, Repository, Clean e Hexagonal no concreto
- Monolito, módulos e serviços: o que cada um custa de verdade
- Dados, cache, fila e consistência eventual
- ADR: registrar a decisão, o contexto e a consequência

## Antes de começar

- [ ] Ter construído alguma coisa de ponta a ponta (nem que seja pequena)
- [ ] Conhecer [banco de dados e SQL](../banco-de-dados-e-sql/) ajuda muito na aula 5
- [ ] Ter passado pela trilha de [Testes](../../ferramentas/testes-e-depuracao/) ajuda na aula 2

## Roteiro

O material fica no **[Café de Estudos](https://estudos.unidunedev.workers.dev/arquitetura)**.

| # | Aula | Do que trata |
|---|---|---|
| 1 | [O que é arquitetura](https://estudos.unidunedev.workers.dev/arquitetura/o-que-e-arquitetura) | Decisões caras de mudar, trade-off e atributos de qualidade. |
| 2 | [Acoplamento e coesão](https://estudos.unidunedev.workers.dev/arquitetura/acoplamento-e-coesao) | Quem depende de quem, e para que lado a seta aponta. |
| 3 | [Camadas e fronteiras](https://estudos.unidunedev.workers.dev/arquitetura/camadas-e-fronteiras) | MVC, Repository, Clean e Hexagonal, sem misticismo. |
| 4 | [Monolito, módulos e serviços](https://estudos.unidunedev.workers.dev/arquitetura/monolito-e-servicos) | O que microsserviço cobra em troca. |
| 5 | [Dados, cache e consistência](https://estudos.unidunedev.workers.dev/arquitetura/dados-cache-e-consistencia) | Onde o dado mora e o que o cache quebra. |
| 6 | [Decidir, documentar e evoluir](https://estudos.unidunedev.workers.dev/arquitetura/decidir-e-documentar) | ADR, dívida escolhida e como trocar o motor andando. |

## Desafios

Os [desafios](desafios/) desta pasta **não têm correção automática** — e não poderiam ter: não existe saída esperada para "qual arquitetura você usaria". Eles são de **projeto e defesa**: você desenha, escreve o ADR e justifica as escolhas para a galera revisar.

Revisar o desafio de outra pessoa conta tanto quanto fazer o seu.

## Para ir além

- [Martin Fowler: catálogo de arquitetura](https://martinfowler.com/architecture/)
- [Architectural Decision Records](https://adr.github.io/) — modelos prontos de ADR
- [The Twelve-Factor App](https://12factor.net/pt_br/) — em português

---

[⬅️ Início](../../README.md)
