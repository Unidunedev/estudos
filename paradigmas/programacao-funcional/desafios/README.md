# 🍯 Desafios de Programação funcional

Dois desafios com correção automática, em qualquer linguagem suportada. A saída é conferida pelo robô — mas o objetivo aqui é **como** você chega nela: sem alterar o que recebeu, sem acumulador mutável espalhado, usando seleção, transformação e combinação.

| # | Desafio | Nível | Assuntos |
|---|---|---|---|
| 01 | [Cardápio filtrado](01-cardapio-filtrado/) | ⭐⭐ | `filter`, `map`, ordenação, soma sem laço |
| 02 | [Relatório por categoria](02-relatorio-por-categoria/) | ⭐⭐⭐ | `reduce` com mapa como acumulador, desempate |

## As regras do paradigma, aplicadas aqui

| Faça | Evite |
|---|---|
| devolver listas novas | `append`/`push` na lista que você recebeu |
| `filter`, `map`, `reduce` (ou compreensões) | laço com variável acumuladora espalhada |
| função que recebe tudo de que precisa | ler variável global dentro da função |
| uma função por responsabilidade | uma função de 40 linhas fazendo tudo |

No **Go**, o laço é idiomático e está liberado: o que vale é manter a função **pura** — recebe a lista, devolve o resultado, não mexe em nada de fora.

## Como funciona

1. Crie `desafios/<desafio>/solucoes/<seu-usuario>.<extensão>`.
2. Entrada pela entrada padrão, saída pela saída padrão, sem mensagens extras.
3. Teste:

```bash
python3 scripts/testar.py paradigmas/programacao-funcional/desafios/01-cardapio-filtrado/solucoes/seu-usuario.py
```

4. Abra o Pull Request contando **qual decisão funcional** você tomou.

Linguagens aceitas: C, Python, Java, JavaScript, TypeScript, Dart e Go.

## Regras da casa

- **Primeiro sozinho, depois com IA.**
- Cuidado com o caso de borda favorito do paradigma: **lista vazia**. Os dois desafios cobram isso de alguma forma.
- `reduce` sem valor inicial quebra em lista vazia. Sempre passe o inicial.

---

[⬅️ Programação funcional](../README.md)
