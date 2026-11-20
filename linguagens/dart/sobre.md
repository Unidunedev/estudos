# 🥤 Sobre o Dart

> Leitura rápida para entender **o que é**, **onde se usa** e **o que os cursos raramente contam**.

## Em uma frase

Dart é uma linguagem **compilada**, de **tipagem estática** com **null safety**, criada pelo Google e usada principalmente para construir apps multiplataforma com o **Flutter**.

## Um pouco de história

- Criada no **Google** e apresentada em **2011**, com a ideia (que não pegou) de substituir o JavaScript nos navegadores.
- Quase foi esquecida, até o **Flutter** (lançado em 2017, versão estável em 2018) escolher o Dart como linguagem.
- O **Dart 2.12** (2021) trouxe o **null safety**; o **Dart 3** (2023) tornou ele obrigatório e trouxe *records*, *patterns* e o `switch` moderno.

## Como o Dart roda

| Modo | Para quê |
|---|---|
| **JIT** (compila enquanto roda) | Desenvolvimento: é o que permite o famoso *hot reload* do Flutter |
| **AOT** (compila antes) | Apps publicados: código de máquina rápido para Android, iOS e desktop |
| **JavaScript / WebAssembly** | Flutter Web |

```bash
dart run programa.dart          # roda
dart compile exe programa.dart  # gera um executável
```

## Onde o Dart é mais usado

| Área | Para quê | Ferramentas famosas |
|---|---|---|
| **Mobile** | Apps Android e iOS com um código só | **Flutter** |
| **Web e desktop** | Os mesmos apps no navegador, Windows, Mac e Linux | Flutter |
| **Back-end** | APIs (menos comum) | Dart Frog, Serverpod, Shelf |

### Trilhas onde ele aparece

| Trilha | Peso do Dart |
|---|---|
| Mobile | ⭐⭐⭐ Com Flutter, uma das duas escolhas principais do mercado (junto com React Native) |
| Front-end | ⭐ Flutter Web, ainda nichado |
| Back-end | ⭐ Pouco usado |

## O que os cursos raramente contam

1. **Quase todo mundo aprende Dart por causa do Flutter**, e tudo bem. Mas vale treinar Dart puro antes: quem não entende parâmetros nomeados, classes e `Future` sofre lendo qualquer tela.
2. **O `!` é uma promessa perigosa.** `nome!` diz "confia, não é nulo". Se for, o app quebra. Trate com `if` ou `??`.
3. **`map` e `where` não devolvem lista.** Devolvem um `Iterable`. Termine com `.toList()`.
4. **O `pub.dev` tem nota para cada pacote.** Antes de instalar, confira a pontuação, a popularidade e se é de um *verified publisher*.
5. **O analisador é seu revisor.** Rode `dart analyze` (ou veja os sublinhados do VS Code): ele avisa de código obsoleto, imports sem uso e más práticas.

## Ecossistema

| | |
|---|---|
| **Gerenciador de pacotes** | `dart pub` / `flutter pub` (pacotes do https://pub.dev) |
| **Arquivo de dependências** | `pubspec.yaml` |
| **Testes** | `package:test` (Dart) e `flutter_test` |
| **Formatador e análise** | `dart format` e `dart analyze` |
| **Documentação oficial** | https://dart.dev |
| **Testar no navegador** | https://dartpad.dev |

---

[⬅️ Dart](README.md)
