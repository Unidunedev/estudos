# 01 · Olá, Dart

> Nível: ⭐ · Assuntos: `stdin`, null safety, interpolação, `if` · Criado por: @clehdev

## Enunciado

Leia o **nome** de uma pessoa, o **ano em que ela nasceu** e o **ano atual**. Mostre a idade e se ela já é maior de idade (18 anos ou mais). Se não for, diga quantos anos faltam.

## Entrada

- Linha 1: o nome.
- Linha 2: o ano de nascimento e o ano atual, separados por espaço.

## Saída

```
NOME tem X anos
```

E depois **uma** destas linhas:

```
Maior de idade
Faltam Y ano(s) para a maioridade
```

## Exemplos

| Entrada | Saída |
|---|---|
| `Ana`<br>`2000 2026` | `Ana tem 26 anos`<br>`Maior de idade` |
| `Caio`<br>`2010 2026` | `Caio tem 16 anos`<br>`Faltam 2 ano(s) para a maioridade` |

## 💡 Dicas

<details>
<summary>Dica 1: lendo do teclado</summary>

```dart
import 'dart:io';

void main() {
  final nome = stdin.readLineSync() ?? '';
}
```

O `?? ''` resolve o `String?` que o `readLineSync` devolve. Veja o null safety em [primeiros passos](https://estudos.unidunedev.workers.dev/dart/primeiros-passos).

</details>

<details>
<summary>Dica 2</summary>

Para a segunda linha: `split(' ')` e `int.parse` em cada parte. Veja [strings](https://estudos.unidunedev.workers.dev/dart/strings).

</details>

## 🎯 Seu primeiro PR aqui

Crie `solucoes/seu-username.dart`, teste com:

```bash
python scripts/testar.py linguagens/dart/desafios/01-ola-dart/solucoes/seu-username.dart
```

E abra o Pull Request!
