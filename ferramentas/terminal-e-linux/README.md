# 🔪 Terminal e Linux

> Dono(a) da pasta: @clehdev · No Café de Estudos: **A faca do chef**

## O que é

A tela preta assusta e depois vicia. Quase todo servidor do mundo roda Linux, e é no terminal que você instala, investiga, corrige e automatiza. Esta trilha começa do zero (o que é aquele cursor piscando) e vai até o que se cobra no trabalho: ligar comandos com canos, permissões, processos e portas, ler log de produção e escrever um script que faz o trabalho chato por você.

## O que você vai aprender

- O que o terminal é, e por que ele é mais rápido que a janelinha
- Navegar, criar, copiar, mover e apagar sem medo
- Ler, filtrar e ligar comandos: `grep`, `find`, canos e redirecionamento
- Permissões, usuários, `sudo` e por que o `chmod 777` é um problema
- Processos, portas, uso de disco e como ler log de verdade
- Variáveis de ambiente, scripts e acesso a um servidor com SSH

## Antes de começar

- [ ] Ter um terminal funcionando (veja abaixo)
- [ ] Saber abrir uma pasta de projeto no seu computador

### Como ter um terminal

| Sistema | O que usar |
|---|---|
| **Windows** | **Git Bash** (vem com o [Git](https://git-scm.com/)) para começar, ou **WSL 2** pela Microsoft Store quando quiser Linux de verdade |
| **Mac** | o **Terminal** que já vem instalado (`⌘ + espaço`, digite "Terminal") |
| **Linux** | `Ctrl + Alt + T` |

> ⚠️ Os desafios desta pasta são scripts `.sh` e precisam do **bash**. No Windows, rode pelo Git Bash ou pelo WSL — pelo PowerShell não funciona.

## Roteiro

O material fica no **[Café de Estudos](https://estudos.unidunedev.workers.dev/terminal)**, com exemplos, quiz e cartões de revisão.

| # | Aula | Do que trata |
|---|---|---|
| 1 | [Por que o terminal](https://estudos.unidunedev.workers.dev/terminal/por-que-o-terminal) | A faca contra o processador de alimentos, e como ter um terminal. |
| 2 | [Navegar e mexer em arquivos](https://estudos.unidunedev.workers.dev/terminal/navegar-e-mexer-em-arquivos) | `cd`, `ls`, `mkdir`, `cp`, `mv`, `rm` e os caminhos que confundem. |
| 3 | [Ler, filtrar e ligar comandos](https://estudos.unidunedev.workers.dev/terminal/ler-filtrar-e-ligar-comandos) | `cat`, `grep`, `find`, canos e redirecionamento. |
| 4 | [Permissões e usuários](https://estudos.unidunedev.workers.dev/terminal/permissoes-e-usuarios) | `rwx`, `chmod`, dono e grupo, `sudo` e o perigo do 777. |
| 5 | [Processos, portas e logs](https://estudos.unidunedev.workers.dev/terminal/processos-portas-e-logs) | Quem está rodando, quem segurou a porta 3000 e como ler log. |
| 6 | [Variáveis, scripts e SSH](https://estudos.unidunedev.workers.dev/terminal/scripts-e-ssh) | Automatizar o chato e entrar no servidor sem decorar senha. |

## Desafios

Os [desafios](desafios/) desta pasta são **scripts de shell** com correção automática: o robô manda a entrada pela entrada padrão e compara a sua saída. Você resolve com `grep`, `sort`, `awk` e companhia — o mesmo que faria investigando um log de produção.

A solução vai em `desafios/<numero-nome>/solucoes/<seu-usuario>.sh`.

## Para ir além

- [Linux Journey](https://linuxjourney.com/) — curso gratuito, do terminal à rede
- [OverTheWire: Bandit](https://overthewire.org/wargames/bandit/) — o terminal em formato de jogo
- [ExplainShell](https://explainshell.com/) — cole um comando e ele explica cada pedaço

---

[⬅️ Início](../../README.md)
