# Instalando o Dart no Mac

> ⏱️ 10 a 30 minutos. **Já tem o Flutter instalado? Então já tem o Dart:** pule para "Testando".

## Já tenho?

```bash
dart --version
```

Apareceu `Dart SDK version: 3.x.x`? Pronto.

## Caminho A: instalar o Flutter (recomendado se você quer fazer apps)

O Flutter já traz o Dart junto. Siga o guia oficial: **https://docs.flutter.dev/get-started/install/macos**. No fim, rode `flutter doctor` e resolva o que ele apontar.

## Caminho B: só o Dart, pelo Homebrew

```bash
brew tap dart-lang/dart
brew install dart
```

## Testando

Feche e abra o Terminal e rode:

```bash
dart --version
```

Crie o arquivo `ola.dart`:

```dart
void main() {
  print('Ola, mundo!');
}
```

E execute:

```bash
dart run ola.dart
```

## VS Code

Instale as extensões **Dart** e **Flutter** (as duas da equipe Dart Code).

## Deu errado?

| Problema | Solução |
|---|---|
| `command not found: dart` | Feche e abra o Terminal. Se instalou o Flutter, confira se a pasta `flutter/bin` está no PATH |
| `dart compile exe` demora | É normal na primeira vez. As próximas são rápidas |
