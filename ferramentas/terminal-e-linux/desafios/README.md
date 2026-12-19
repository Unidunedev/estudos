# 🔪 Desafios de Terminal e Linux

Aqui a solução é um **script de shell** (`.sh`), e a correção é automática: o robô manda a entrada pela entrada padrão e compara a sua saída, linha por linha.

É o mesmo tipo de trabalho que você faria investigando um log às 2h da manhã — só que com o resultado conferido na hora.

| # | Desafio | Nível | Assuntos |
|---|---|---|---|
| 01 | [Relatório do log](01-relatorio-do-log/) | ⭐⭐ | canos, `awk`, `sort`, `uniq`, contagem |
| 02 | [Top do cardápio](02-top-do-cardapio/) | ⭐⭐⭐ | acumulador no `awk`, ordenação com desempate |

## Como funciona

1. Crie `desafios/<desafio>/solucoes/<seu-usuario>.sh` (o nome do arquivo é o seu usuário do GitHub, em minúsculas).
2. A entrada vem pela **entrada padrão** — nada de `read` pedindo dado para o usuário, nada de ler arquivo.
3. A saída vai para a **saída padrão**, exatamente no formato do enunciado (sem mensagens extras como "Digite...").
4. Teste localmente antes de abrir o PR:

```bash
python3 scripts/testar.py ferramentas/terminal-e-linux/desafios/01-relatorio-do-log/solucoes/seu-usuario.sh
```

## Requisitos

| Sistema | O que precisa |
|---|---|
| Linux / Mac | nada: o bash já está aí |
| Windows | **Git Bash** (vem com o Git) ou **WSL 2**. Pelo PowerShell não funciona |

## Regras da casa

- **Primeiro sozinho, depois com IA.** Tente, erre, descubra. Depois compare, se quiser.
- Pode usar qualquer comando comum de Unix: `grep`, `awk`, `sed`, `sort`, `uniq`, `cut`, `wc`, `head`, `tail`, `tr`.
- Comece o script com `#!/usr/bin/env bash` e `set -euo pipefail` — o padrão da aula 6.
- **Aspas em toda variável.** O [ShellCheck](https://www.shellcheck.net/) aponta isso de graça; rode antes de enviar.

## Quer propor um desafio?

Abra uma issue com a ideia (enunciado, entrada, saída e pelo menos três casos de teste, incluindo um difícil). O guia completo está no [CONTRIBUTING](../../../CONTRIBUTING.md).

---

[⬅️ Terminal e Linux](../README.md)
