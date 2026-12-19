# 🧾 Segurança para devs

> Dono(a) da pasta: @clehdev · No Café de Estudos: **A vigilância sanitária**

## O que é

Segurança não é só trabalho da equipe de segurança: a maioria das falhas nasce em código comum. Esta trilha mostra o que todo dev precisa saber para não deixar portas abertas: pensar como quem ataca, guardar senhas do jeito certo, manter segredos fora do código, desconfiar da entrada do usuário, proteger o navegador e usar o OWASP Top 10 como checklist. Sem ensinar a invadir: ensinando a fechar as portas.

## O que você vai aprender

- Os três pilares e a modelagem de ameaças
- Senhas com hash e sal, 2FA e um login bem feito
- Segredos fora do código e o que fazer quando vazam
- Injeção de SQL, validação de entrada e lista de permitidos
- XSS, cookies de sessão e HTTPS
- OWASP Top 10, controle de acesso e engenharia social

## Antes de começar

- [ ] Saber o básico de uma linguagem
- [ ] Ter feito (ou estar fazendo) [Banco de dados e SQL](../banco-de-dados-e-sql/)

## Roteiro

O material fica no **[Café de Estudos](https://estudos.unidunedev.workers.dev/seguranca)**, com exemplos, quiz e cartões de revisão.

| # | Aula | Do que trata |
|---|---|---|
| 1 | [Pensar em segurança](https://estudos.unidunedev.workers.dev/seguranca/pensar-em-seguranca) | A vigilância sanitária, os três pilares e a modelagem de ameaças. |
| 2 | [Senhas e autenticação](https://estudos.unidunedev.workers.dev/seguranca/senhas-e-autenticacao) | Hash, sal, frases-senha e 2FA. |
| 3 | [Segredos fora do código](https://estudos.unidunedev.workers.dev/seguranca/segredos-no-codigo) | .env, chaves públicas e secretas, e o que fazer quando vaza. |
| 4 | [Injeção e validação de entrada](https://estudos.unidunedev.workers.dev/seguranca/injecao-e-validacao) | O texto que vira comando e a porta da cozinha. |
| 5 | [O navegador e o XSS](https://estudos.unidunedev.workers.dev/seguranca/o-navegador-e-o-xss) | Escapar a saída, cookies protegidos e HTTPS. |
| 6 | [OWASP Top 10 e engenharia social](https://estudos.unidunedev.workers.dev/seguranca/owasp-e-engenharia-social) | O checklist do mercado e o ataque às pessoas. |

## Onde praticar

- O **[OWASP Juice Shop](https://owasp.org/www-project-juice-shop/)**: uma loja feita para ser atacada, com desafios de verdade (rode no **seu** computador).
- O **[PortSwigger Web Security Academy](https://portswigger.net/web-security)**: laboratórios gratuitos de XSS, injeção e controle de acesso.

> ⚠️ Pratique só em sistemas feitos para isso ou que são **seus**. Testar ataques em sites dos outros é crime.

---

[⬅️ Início](../../README.md)
