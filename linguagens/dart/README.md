# 🥤 Dart

> Dono(a) da pasta: @clehdev · Nível: iniciante → primeiro app Flutter

## O que é

Dart é a linguagem do **Flutter**, o kit do Google para criar apps de **Android, iPhone, web e computador** com um código só. É tipada, com **null safety**, e tem cara de Java e JavaScript juntos. No Café de Estudos ela é o smoothie: tudo batido num copo só. Leia o **[sobre o Dart](sobre.md)**.

## Antes de começar

- [ ] Ler os [fundamentos](../../fundamentos/)
- [ ] Ter feito (ou estar fazendo) a [lógica de programação](../../disciplinas/logica/)
- [ ] Instalar: [Windows](instalacao/windows.md) · [Mac](instalacao/mac.md)

## Roteiro

O material fica no **[Café de Estudos](https://estudos.unidunedev.workers.dev/dart)**, com exemplos que abrem direto no DartPad. Aqui ficam os desafios com correção automática.

| # | Assunto | Material | Desafios |
|---|---|---|---|
| 1 | `main`, `final`, tipos e null safety | [01 · Primeiros passos](https://estudos.unidunedev.workers.dev/dart/primeiros-passos) | [01 · Olá, Dart](desafios/01-ola-dart/) |
| 2 | `if`, `switch` moderno e laços | [02 · Decisões e repetições](https://estudos.unidunedev.workers.dev/dart/decisoes-e-repeticoes) | Os de [lógica](../../disciplinas/logica/) (em Dart!) |
| 3 | `List`, `Map`, `Set`, `where` e `fold` | [03 · Listas e mapas](https://estudos.unidunedev.workers.dev/dart/listas-e-mapas) | [02 · Carrinho](desafios/02-carrinho/) |
| 4 | Textos e `tryParse` | [04 · Strings](https://estudos.unidunedev.workers.dev/dart/strings) | [02 · Carrinho](desafios/02-carrinho/) |
| 5 | Parâmetros nomeados e callbacks | [05 · Funções](https://estudos.unidunedev.workers.dev/dart/funcoes) | [Lógica 06 · Fatorial](../../disciplinas/logica/desafios/06-fatorial/) |
| 6 | Classes, `_`, getters e herança | [06 · Classes e objetos](https://estudos.unidunedev.workers.dev/dart/classes-e-objetos) | [02 · Carrinho](desafios/02-carrinho/) (com uma classe!) |
| 7 | `Future`, `async`/`await` e o primeiro widget | [07 · Assíncrono e Flutter](https://estudos.unidunedev.workers.dev/dart/assincrono-e-flutter) | — (o app roda no DartPad) |

## Como rodar

```bash
dart run programa.dart
```

## Nos desafios

- O arquivo se chama `seu-username.dart`, com uma função `main`.
- Os desafios daqui são de **terminal** (Dart puro, sem Flutter). Leia a entrada assim:

```dart
import 'dart:io';

void main() {
  final linha = stdin.readLineSync() ?? '';
}
```

- O `readLineSync()` devolve `String?`: ele é `null` quando a entrada acaba. O null safety vai te obrigar a tratar isso.
- A correção compila com `dart compile exe` antes de rodar os testes. Erro de tipo não deixa compilar.

## Quer mais treino?

A trilha de Dart do **[Exercism](https://exercism.org/tracks/dart)** é gratuita, roda no navegador e tem mentoria voluntária. Resolva sem IA e compare depois.

---

[⬅️ Início](../../README.md)
