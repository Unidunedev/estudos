# 🥄 Desafios de Testes e depuração

Estes desafios são diferentes dos outros do repositório: cada um começa com **um código que parece certo e erra**. A sua missão é entender o bug, escrever a versão correta e, de quebra, listar os testes que teriam pegado o problema.

| # | Desafio | Nível | O bug escondido |
|---|---|---|---|
| 01 | [O fechamento que perdia centavo](01-fechamento-de-caixa/) | ⭐⭐ | dinheiro guardado em ponto flutuante |
| 02 | [O termômetro que esquecia o frio](02-termometro/) | ⭐⭐ | máxima e mínima inicializadas em zero, e lista vazia |

## Como funciona

1. Leia a história e **tente achar o bug antes de programar**. Anote a sua hipótese.
2. Escreva a sua solução em `desafios/<desafio>/solucoes/<seu-usuario>.<extensão>`.
3. Teste localmente:

```bash
python3 scripts/testar.py ferramentas/testes-e-depuracao/desafios/01-fechamento-de-caixa/solucoes/seu-usuario.py
```

4. No Pull Request, escreva **duas linhas**: qual era o bug e como você evitou.

Linguagens aceitas: C, Python, Java, JavaScript, TypeScript, Dart e Go.

## O método (da aula 5)

Quando um teste falhar, não saia mudando no escuro:

1. **Observar** — leia a saída esperada e a obtida, lado a lado.
2. **Reproduzir** — rode só aquele caso, isolado.
3. **Hipótese** — "acho que é X, porque Y".
4. **Experimento** — mude **uma** coisa e confira.
5. **Provar** — corrija e escreva o teste que teria pegado.

## Regras da casa

- **Primeiro sozinho, depois com IA.** Esses dois bugs são exatamente o tipo de coisa que passa despercebida quando o código vem pronto.
- Entrada pela entrada padrão, saída pela saída padrão, sem mensagens extras.
- Nada de `Digite um número:` na saída — isso quebra a comparação.

## Quer propor um desafio?

Esta pasta aceita um formato especial: **desafio de bug**. Traga um código curto que erra num caso específico, o enunciado do comportamento certo e pelo menos três testes, sendo um deles o que revela o bug. Abra uma issue com a ideia.

---

[⬅️ Testes e depuração](../README.md)
