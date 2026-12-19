# 02 · Pedidos por status

> Nível: ⭐⭐ · Assuntos: unions, type guards, `Record` · Criado por: @clehdev

## Enunciado

O painel da cozinha recebe, a cada linha, o **número do pedido** e o **status** dele. Conte quantos pedidos estão em cada status.

Os status válidos são **só** `aberto`, `preparando` e `entregue`. Qualquer outra coisa (um status desconhecido, uma linha sem status) conta como **inválida**.

## Entrada

Uma linha por pedido, no formato `NUMERO STATUS`, até a linha `FIM`.

## Saída

Sempre as três linhas abaixo, nesta ordem:

```
aberto: X
preparando: Y
entregue: Z
```

E, **só se houver** linhas inválidas, uma quarta linha: `invalidos: W`.

## Exemplo

Entrada:
```
10 entregue
11 cancelado
12 entregue
13
FIM
```

Saída:
```
aberto: 0
preparando: 0
entregue: 2
invalidos: 2
```

## 💡 Dicas

<details>
<summary>Dica 1</summary>

Crie `type Status = "aberto" | "preparando" | "entregue";` e um contador `Record<Status, number>` começando tudo em zero. Veja [TypeScript no projeto](https://estudos.unidunedev.workers.dev/typescript/typescript-no-projeto) (utility types).

</details>

<details>
<summary>Dica 2: o texto que vem da entrada é string, não Status</summary>

Para o TypeScript aceitar `contagem[status]`, você precisa **provar** que o texto é um `Status`. Uma função com retorno `valor is Status` faz isso (é um *type guard*). Veja [generics e narrowing](https://estudos.unidunedev.workers.dev/typescript/generics-e-narrowing).

</details>
