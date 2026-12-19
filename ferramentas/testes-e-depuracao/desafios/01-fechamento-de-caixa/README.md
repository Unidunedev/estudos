# 01 · O fechamento que perdia centavo

> Nível: ⭐⭐ · Assuntos: dinheiro, ponto flutuante, caso de borda, depuração · Criado por: @clehdev · Qualquer linguagem suportada

## A história

O caixa da cafeteria fecha o dia com diferença de centavos. Às vezes bate, às vezes falta um centavo, e ninguém entende por quê. O código parece certo:

```python
def fechar_caixa(itens, percentual):
    subtotal = 0
    for preco, quantidade in itens:
        subtotal += preco * quantidade          # 👀

    desconto = int(subtotal * 100 * percentual / 100) / 100
    total = subtotal - desconto
    return subtotal, desconto, total
```

**O seu trabalho não é copiar essa função.** É escrever um programa que faça o fechamento **certo**, e entender por que o de cima erra.

## Enunciado

Leia os itens do dia e o percentual de desconto, e imprima o fechamento.

## Entrada

- Linha 1: `N`, a quantidade de itens (inteiro, pelo menos 1).
- Próximas `N` linhas: `nome preco quantidade`
  - `nome` sem espaço e sem acento;
  - `preco` sempre com **duas casas decimais** e ponto (ex.: `5.50`);
  - `quantidade` inteira e positiva.
- Última linha: o **percentual de desconto**, inteiro de 0 a 100.

## Saída

Três linhas, com **exatamente duas casas decimais**:

```
Subtotal: <soma de preco * quantidade>
Desconto: <percentual aplicado sobre o subtotal, truncado nos centavos>
Total: <subtotal - desconto>
```

> ⚠️ **Truncado** quer dizer cortado para baixo, não arredondado: um desconto de `13.9455` vira `13.94`.

## Exemplo

Entrada:

```
3
cafe 5.50 2
pao 3.25 4
bolo 12.90 1
10
```

Saída:

```
Subtotal: 36.90
Desconto: 3.69
Total: 33.21
```

## O que esse desafio está testando

Um dos testes soma **dez vezes o valor `0.10`** e aplica 33% de desconto. Se o seu programa guardar dinheiro em número quebrado (ponto flutuante), a soma vira `0.9999999999999999` e o desconto truncado sai **um centavo menor** do que deveria.

Esse não é um detalhe de prova: é o bug que faz o caixa de uma loja fechar com diferença todo dia.

## Dicas

<details>
<summary>A regra de ouro do dinheiro</summary>

Dinheiro **não** se guarda em `float`/`double`. Converta tudo para **centavos (número inteiro)** logo na leitura, faça as contas com inteiros e só formate com vírgula na hora de imprimir.

`5.50` → `550` centavos. No fim, `centavos // 100` e `centavos % 100` dão as duas partes.

</details>

<details>
<summary>Como converter para centavos sem erro</summary>

Não use `int(float(preco) * 100)` — isso traz o mesmo problema de volta (`int(0.07 * 100)` pode dar `6`). Separe o texto no ponto e junte as partes:

```python
reais, _, cents = preco.partition(".")
total_em_centavos = int(reais) * 100 + int(cents)
```

</details>

<details>
<summary>Truncar sem arredondar</summary>

Com inteiros, a divisão inteira já trunca: `subtotal * percentual // 100`.

</details>

## Regras

- Qualquer linguagem suportada (C, Python, Java, JavaScript, TypeScript, Dart, Go).
- Entrada pela entrada padrão, saída pela saída padrão, sem mensagens extras.
- **Primeiro sozinho, depois com IA.** Esse desafio é exatamente sobre o tipo de erro que a IA comete quando o pedido não menciona dinheiro.

## Como enviar

1. Crie `solucoes/seu-usuario.<extensão>` nesta pasta.
2. Teste: `python3 scripts/testar.py ferramentas/testes-e-depuracao/desafios/01-fechamento-de-caixa/solucoes/seu-usuario.py`
3. **Escreva no PR**, em duas linhas, qual era o problema da função da história e como você evitou.

---

[⬅️ Desafios de Testes e depuração](../README.md)
