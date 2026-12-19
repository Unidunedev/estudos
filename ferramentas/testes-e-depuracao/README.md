# 🥄 Testes e depuração

> Dono(a) da pasta: @clehdev · No Café de Estudos: **A colher de prova**

## O que é

Duas habilidades que aparecem em toda vaga e quase nenhum curso ensina direito: **provar que o seu código funciona** e **descobrir por que ele parou de funcionar**. Aqui você escreve o primeiro teste automatizado na sua linguagem, aprende o que vale testar (e o que é perda de tempo), conhece dublês e teste de integração, e troca o chute pela depuração científica.

## O que você vai aprender

- Por que testar, e o que **não** vale a pena testar
- O primeiro teste automatizado em Python, Java, JavaScript e Go
- Preparar, executar, verificar: a anatomia de um bom teste
- Casos de borda, dados de teste e nomes que explicam a falha
- Dublês (mock, stub, fake) e teste de integração
- Depuração científica: hipótese, depurador, log e `git bisect`
- TDD, cobertura honesta e testes rodando no CI

## Antes de começar

- [ ] Saber o básico de pelo menos uma linguagem
- [ ] Ter o [Git e GitHub](../git-e-github/) no sangue (os desafios terminam em PR)

## Roteiro

O material fica no **[Café de Estudos](https://estudos.unidunedev.workers.dev/testes)**.

| # | Aula | Do que trata |
|---|---|---|
| 1 | [Por que testar](https://estudos.unidunedev.workers.dev/testes/por-que-testar) | O custo do bug cresce, e o teste é a rede embaixo. |
| 2 | [O primeiro teste automatizado](https://estudos.unidunedev.workers.dev/testes/o-primeiro-teste) | Do `assert` na mão ao framework, nas quatro linguagens. |
| 3 | [O que vale testar](https://estudos.unidunedev.workers.dev/testes/o-que-vale-testar) | Preparar, executar, verificar; casos de borda e bons nomes. |
| 4 | [Dublês e teste de integração](https://estudos.unidunedev.workers.dev/testes/dubles-e-integracao) | Mock, stub e fake: quando fingir e quando testar de verdade. |
| 5 | [Depuração científica](https://estudos.unidunedev.workers.dev/testes/depuracao-cientifica) | Hipótese, depurador, log, bissecção e caso mínimo. |
| 6 | [TDD, cobertura e CI](https://estudos.unidunedev.workers.dev/testes/tdd-cobertura-e-ci) | Teste antes, a mentira dos 100% e o robô do seu PR. |

## Desafios

Os [desafios](desafios/) desta pasta têm um formato próprio: **cada um começa com um código que parece certo e erra**. Você acha o bug, escreve a versão correta e explica no PR o que estava acontecendo.

## Ferramentas por linguagem

| Linguagem | Framework | Comando |
|---|---|---|
| Python | pytest | `pytest -v` |
| JavaScript / TypeScript | Vitest ou Jest | `npx vitest` |
| Java | JUnit 5 | `mvn test` |
| Go | biblioteca padrão | `go test ./...` |
| Dart | `package:test` | `dart test` |

## Para ir além

- [Python: unittest](https://docs.python.org/pt-br/3/library/unittest.html) — a biblioteca que já vem com a linguagem
- [Vitest](https://vitest.dev/guide/) — o padrão moderno no mundo JavaScript
- [JUnit 5](https://junit.org/junit5/docs/current/user-guide/) — o guia oficial, com exemplo de cada anotação

---

[⬅️ Início](../../README.md)
