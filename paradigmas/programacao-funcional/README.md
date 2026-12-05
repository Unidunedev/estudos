# 🍯 Programação funcional

> Dono(a) da pasta: @clehdev · No Café de Estudos: **Mel: puro, sempre igual**

## O que é

O outro jeito de organizar código, e o que mais cresceu nos últimos anos: em vez de objetos que guardam estado e mudam, **funções que recebem valores e devolvem valores novos**, sem mexer em nada por fora.

Você já usa funcional sem saber toda vez que escreve um `map` ou um `filter`. Esta trilha mostra o paradigma inteiro, com exemplos nas linguagens do cardápio, e termina no uso realista: misturado com orientação a objetos, no código de todo dia.

## O que você vai aprender

- Função pura, efeito colateral e por que isso facilita testar
- Imutabilidade: copiar em vez de alterar, e quando isso custa caro
- `map`, `filter` e `reduce` substituindo a maior parte dos laços
- Funções de ordem superior, closure e composição
- Erro como valor: opcional, resultado e o fim do nulo solto
- Como aplicar funcional no código que você já escreve hoje

## Antes de começar

- [ ] Saber o básico de uma linguagem (variáveis, funções, listas)
- [ ] Ter visto [Orientação a Objetos](../orientacao-a-objetos/) ajuda a comparar os dois paradigmas, mas não é obrigatório

## Roteiro

O material fica no **[Café de Estudos](https://estudos.unidunedev.workers.dev/funcional)**.

| # | Aula | Do que trata |
|---|---|---|
| 1 | [Função pura e efeito colateral](https://estudos.unidunedev.workers.dev/funcional/funcao-pura-e-efeito) | A receita que não suja a cozinha. |
| 2 | [Imutabilidade](https://estudos.unidunedev.workers.dev/funcional/imutabilidade) | Em vez de mexer no pote, servir um novo. |
| 3 | [map, filter e reduce](https://estudos.unidunedev.workers.dev/funcional/map-filter-reduce) | Os três que substituem quase todo laço. |
| 4 | [Ordem superior e composição](https://estudos.unidunedev.workers.dev/funcional/ordem-superior-e-composicao) | Função que recebe função, closure e `pipe`. |
| 5 | [Erro como valor](https://estudos.unidunedev.workers.dev/funcional/erro-como-valor) | Opcional, resultado e o fim do nulo solto. |
| 6 | [Funcional no dia a dia](https://estudos.unidunedev.workers.dev/funcional/funcional-no-dia-a-dia) | Núcleo puro, borda suja, no código real. |

## Desafios

Os [desafios](desafios/) aceitam **qualquer linguagem suportada**, e a correção é automática. O diferencial é o **como**: sem alterar o que você recebeu, usando seleção, transformação e combinação.

## Os sete hábitos (o resumo da trilha)

1. Não altere o parâmetro que recebeu.
2. Separe a decisão (pura) do efeito (gravar, enviar).
3. Injete tempo e sorteio por parâmetro.
4. Prefira transformar a acumular.
5. Deixe a falha aparecer na assinatura.
6. Funções pequenas e com nome.
7. Estado compartilhado é exceção, não regra.

## Para ir além

- [MDN: métodos de array](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [Python: functools](https://docs.python.org/pt-br/3/library/functools.html)
- [Java: java.util.function](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/function/package-summary.html)

---

[⬅️ Início](../../README.md)
