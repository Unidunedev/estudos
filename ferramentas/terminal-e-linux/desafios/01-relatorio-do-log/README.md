# 01 · Relatório do log

> Nível: ⭐⭐ · Assuntos: canos, `awk`, `sort`, `uniq`, contagem · Criado por: @clehdev · Shell (`.sh`)

## Enunciado

São 2h da manhã e o site caiu. Você tem o log de acesso e precisa de três números **rápido**: quantas requisições chegaram, quantas deram erro e qual endereço está batendo mais na porta.

Escreva um **script de shell** que lê o log pela entrada padrão e imprime o relatório.

## Entrada

Uma linha por requisição, com quatro campos separados por espaço:

```
IP METODO CAMINHO STATUS
```

O status é um número de três dígitos. Considere **erro** todo status **maior ou igual a 400**.

## Saída

Exatamente três linhas, sem acento:

```
Requisicoes: <total de linhas>
Erros: <quantas tiveram status >= 400>
IP campeao: <ip que mais aparece> (<quantas vezes>)
```

Em caso de empate no IP campeão, mostre o que vier **primeiro em ordem alfabética**.

## Exemplo

Entrada:

```
192.168.0.14 GET /produtos 200
192.168.0.22 GET /login 200
192.168.0.14 POST /login 401
10.0.0.3 GET /produtos 200
192.168.0.14 GET /carrinho 500
```

Saída:

```
Requisicoes: 5
Erros: 2
IP campeao: 192.168.0.14 (3)
```

## Regras

- A solução é um arquivo `.sh`, rodado com **bash**.
- Nada de pedir dados ao usuário: a entrada vem pela entrada padrão.
- Pode usar qualquer comando comum de Unix (`grep`, `awk`, `sort`, `uniq`, `wc`, `cut`, `head`).
- Resolva **sem IA** na primeira tentativa. Depois, se quiser, compare a sua solução com a dela.

## Dicas

<details>
<summary>Como contar o campeão</summary>

A receita do "top" da aula 3: pegue a coluna do IP, ordene, conte as repetições e ordene de novo pelo número.

```bash
awk '{print $1}' | sort | uniq -c | sort -k1,1nr -k2,2 | head -1
```

O `sort -k1,1nr -k2,2` ordena pela **contagem** (numérica, decrescente) e, no empate, pelo **IP** em ordem alfabética.

</details>

<details>
<summary>Como ler a entrada mais de uma vez</summary>

A entrada padrão só pode ser consumida uma vez. Guarde num variável antes:

```bash
entrada=$(cat)
printf '%s\n' "$entrada" | wc -l
```

</details>

## Como enviar

1. Crie `solucoes/seu-usuario.sh` nesta pasta (o nome do arquivo é o seu usuário do GitHub, em minúsculas).
2. Teste: `python3 scripts/testar.py ferramentas/terminal-e-linux/desafios/01-relatorio-do-log/solucoes/seu-usuario.sh`
3. Abra o Pull Request.

> 💡 No Windows, rode pelo **Git Bash** ou pelo **WSL**: o PowerShell não executa `.sh`.

---

[⬅️ Desafios de Terminal](../README.md)
