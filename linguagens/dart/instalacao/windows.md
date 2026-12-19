# Instalando o Dart no Windows

> ⏱️ 10 a 30 minutos. **Já tem o Flutter instalado? Então já tem o Dart:** pule para "Testando".

## Já tenho?

```powershell
dart --version
```

Apareceu `Dart SDK version: 3.x.x`? Pronto.

## Caminho A: instalar o Flutter (recomendado se você quer fazer apps)

O Flutter já traz o Dart junto. Siga o guia oficial: **https://docs.flutter.dev/get-started/install/windows**. No fim, rode `flutter doctor` e resolva o que ele apontar.

## Caminho B: só o Dart (mais leve, para os desafios de terminal)

Com o [Chocolatey](https://chocolatey.org/install) instalado, num PowerShell **como administrador**:

```powershell
choco install dart-sdk
```

> Outras opções estão em **https://dart.dev/get-dart**.

## Testando

**Feche e abra** o PowerShell e rode:

```powershell
dart --version
```

Crie o arquivo `ola.dart`:

```dart
void main() {
  print('Ola, mundo!');
}
```

E execute:

```powershell
dart run ola.dart
```

## VS Code

Instale as extensões **Dart** e **Flutter** (as duas da equipe Dart Code).

## Deu errado?

| Problema | Solução |
|---|---|
| `dart` não é reconhecido | Feche e abra o terminal. Se instalou o Flutter, confira se a pasta `flutter\bin` está no PATH |
| `dart compile exe` demora | É normal na primeira vez: ele prepara tudo. As próximas são rápidas |
