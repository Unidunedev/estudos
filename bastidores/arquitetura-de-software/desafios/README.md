# 🧑‍🍳 Desafios de Arquitetura

Aqui não tem robô corrigindo: arquitetura não tem saída esperada, tem **justificativa**. Cada desafio termina num arquivo que a galera lê e comenta.

> Onde colocar: crie `bastidores/arquitetura-de-software/estudos/seu-usuario/` no seu fork e mande o PR. Um arquivo por desafio.

## 01 · O mapa das decisões ⭐

Escolha um projeto (seu, da faculdade, ou um app que você usa muito) e liste **dez decisões** já tomadas: linguagem, banco, onde roda, como o front fala com o back, onde ficam as regras de negócio, como os segredos são guardados, como é o deploy, o que acontece no erro, quem é dono de qual dado.

Para cada uma, classifique o **custo de mudar**: baixo (horas), médio (dias), alto (semanas ou meses). Para as três de custo alto, escreva o que elas ganham e o que custam.

✅ Pronto quando: as três decisões caras tiverem o lado bom **e** o lado ruim escritos.

## 02 · As seis perguntas ⭐⭐

Responda, com números de verdade, sobre o mesmo projeto:

1. Dá para trocar o provedor de e-mail (ou de pagamento) sem mexer na regra de negócio?
2. Dá para testar o cálculo principal sem subir banco?
3. Quanto tempo leva do commit até estar no ar?
4. Quanto tempo uma pessoa nova leva para entregar algo sozinha?
5. Quando quebra, dá para saber qual parte falhou só pelo log?
6. Se o uso dobrar amanhã, o que quebra primeiro?

✅ Pronto quando: a pior resposta tiver um parágrafo dizendo o que você mudaria.

## 03 · Inverter uma dependência ⭐⭐⭐

Encontre no seu código uma regra de negócio que importa banco, e-mail, HTTP ou relógio diretamente.

1. Defina uma interface (protocolo, interface, tipo) com o **mínimo** que a regra precisa.
2. Receba a implementação por parâmetro.
3. Escreva um teste da regra com um dublê, **sem subir nada**, e anote quantos milissegundos ele leva.
4. Escreva duas linhas sobre o que ficou **pior** com a inversão (sempre tem um lado que paga).

✅ Pronto quando: existir um teste rápido da regra e o item 4 estiver respondido com honestidade.

## 04 · Travar a fronteira ⭐⭐

Escreva uma **função de aptidão**: um teste automatizado que falha se alguém importar infraestrutura dentro do domínio (ou outra regra arquitetural do seu projeto). Coloque no CI.

✅ Pronto quando: você quebrar a regra de propósito num commit de teste e o CI ficar vermelho.

## 05 · Dividir sem microsserviço ⭐⭐⭐

Pegue um sistema e liste as **capacidades de negócio** (catálogo, carrinho, pagamento, entrega...), não as camadas. Para cada uma: quem é o dono, quais dados são dela, com quem precisa falar.

Depois aplique o **teste de realidade** da aula 4 (as cinco perguntas) e escreva a conclusão: monolito modular ou serviços? Justifique no formato "depende de X; eu faria A, porque ganho Y e pago Z".

✅ Pronto quando: a conclusão citar pelo menos dois números do seu contexto (times, volume, deploys por semana).

## 06 · A saga ⭐⭐⭐

Escolha uma operação que atravessa várias partes (confirmar pedido, por exemplo) e escreva os passos da **saga**, com a **compensação** de cada um. Depois descreva como você garantiria **idempotência** se a mesma mensagem chegasse duas vezes.

✅ Pronto quando: existir compensação para todo passo que tem efeito no mundo (cobrar, reservar, emitir).

## 07 · O ADR ⭐⭐

Escreva um ADR de verdade para uma decisão já tomada no seu projeto, com as cinco seções: contexto (com número), decisão, consequências **boas e ruins**, e alternativas recusadas com o motivo.

Guarde em `docs/adr/0001-....md` no **seu** projeto e traga o link no PR.

✅ Pronto quando: as consequências ruins estiverem escritas. Sem elas, não é ADR, é propaganda.

## 08 · Revisar o de outra pessoa ⭐⭐

Pegue o PR de alguém e comente:

- uma coisa que você faria diferente, **com o motivo**;
- uma consequência ruim que a pessoa não listou;
- uma pergunta de contexto que mudaria a decisão ("quantos usuários simultâneos?").

✅ Pronto quando: a pessoa conseguir melhorar o documento a partir do seu comentário.

---

> 🤝 Regra da casa: crítica sobre a decisão, nunca sobre a pessoa. E toda crítica vem com o "porque".

[⬅️ Arquitetura de software](../README.md)
