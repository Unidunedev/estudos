# 02 · O termômetro que esquecia o frio

> Nível: ⭐⭐ · Assuntos: casos de borda, inicialização, lista vazia, depuração · Criado por: @clehdev · Qualquer linguagem suportada

## A história

O painel da câmara fria mostra a temperatura máxima e a mínima do dia. Funcionou o ano inteiro. Chegou o inverno, a câmara passou o dia abaixo de zero — e o painel começou a mostrar **máxima de 0.0**, que nunca aconteceu.

O código suspeito:

```python
def resumo(leituras):
    maxima = 0
    minima = 0
    for t in leituras:
        if t > maxima:
            maxima = t
        if t < minima:
            minima = t
    return maxima, minima
```

Dá para ver o problema? E repare que ele **passa** em qualquer teste com temperaturas positivas e negativas misturadas — por isso ficou escondido tanto tempo.

## Enunciado

Leia as leituras do dia e imprima o resumo.

## Entrada

- Linha 1: `N`, a quantidade de leituras (inteiro, **pode ser zero**).
- Próximas `N` linhas: uma temperatura por linha, com **uma casa decimal** e ponto, podendo ser negativa (ex.: `-15.5`).

## Saída

Se `N` for **zero**, exatamente uma linha:

```
Sem leituras
```

Caso contrário, três linhas, com **uma casa decimal**:

```
Maxima: <maior temperatura>
Minima: <menor temperatura>
Abaixo de zero: <quantas leituras são menores que zero>
```

> Zero não conta como "abaixo de zero": `0.0` não entra na contagem.

## Exemplo

Entrada:

```
5
12.5
-3.0
7.2
-15.5
0.0
```

Saída:

```
Maxima: 12.5
Minima: -15.5
Abaixo de zero: 2
```

## O que esse desafio está testando

Três armadilhas, uma em cada teste:

| Caso | O que quebra |
| --- | --- |
| Todas as leituras **negativas** | máxima inicializada em zero |
| Todas as leituras **positivas** | mínima inicializada em zero |
| **Zero** leituras | dividir, comparar ou imprimir uma lista vazia |

É a lista de casos de borda da aula 3 em forma de desafio: vazio, todos de um lado, todos do outro.

## Dicas

<details>
<summary>Como inicializar máxima e mínima</summary>

Nunca com zero. Duas formas certas:

1. Começar com a **primeira leitura** e comparar a partir da segunda.
2. Usar a função pronta da linguagem (`max`, `min`, `Math.max`, `Collections.max`) sobre a lista inteira.

</details>

<details>
<summary>O caso de zero leituras</summary>

Trate **antes** de qualquer conta: leia o `N`, e se for zero, imprima a mensagem e encerre. Tentar calcular máximo de lista vazia lança exceção em quase toda linguagem.

</details>

## Desafio extra (não vale nota, vale aprendizado)

Antes de enviar, escreva **os quatro testes** desse programa no formato da trilha: um para cada caso de borda acima, mais o caso normal. Cole-os no PR. Essa é a parte que a aula 3 chama de "o bug mora na beirada".

## Regras

- Qualquer linguagem suportada.
- Entrada pela entrada padrão, saída pela saída padrão, sem mensagens extras.
- **Primeiro sozinho, depois com IA.**

## Como enviar

1. Crie `solucoes/seu-usuario.<extensão>` nesta pasta.
2. Teste: `python3 scripts/testar.py ferramentas/testes-e-depuracao/desafios/02-termometro/solucoes/seu-usuario.py`
3. No PR, diga **qual caso de borda** você acha que mais derruba gente nesse desafio.

---

[⬅️ Desafios de Testes e depuração](../README.md)
