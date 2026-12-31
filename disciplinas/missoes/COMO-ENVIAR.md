# 📬 Como enviar a sua missão

Você resolveu a missão no papel, passou para o editor e o programa funciona. Agora falta **mostrar para a comunidade**: a sua solução entra neste repositório por um **Pull Request (PR)**.

Calma, é mais simples do que parece. Este guia vai devagar, um clique de cada vez. Se travar em qualquer passo, mande um print no grupo e marque um dos administradores. Ninguém aqui nasceu sabendo fazer PR. 💜

> **Primeira vez com Git?** Use o **Caminho A**, todo pelo navegador. O **Caminho B** é para quem já usa o terminal.

---

## Antes de começar: três coisas para conferir

1. **Você tem conta no GitHub.** Se não tiver, crie em [github.com/signup](https://github.com/signup). Anote o seu **username**: é o nome que aparece em `github.com/seu-username`.
2. **Você sabe o número e o nome da pasta da sua missão.** Veja a lista no [cardápio das missões](README.md#o-cardápio). Exemplo: a missão do gatinho é `13-gatinho`.
3. **O seu programa imprime exatamente o que o enunciado pede.** O robô compara a saída letra por letra. Então:
   - **não** imprima perguntas como `Digite a altura:`;
   - use **ponto** nas casas decimais (`2.00`, não `2,00`);
   - respeite maiúsculas e minúsculas e o texto do enunciado.

---

## Caminho A: tudo pelo navegador (recomendado)

### 1. Faça o fork

O fork é uma **cópia deste repositório na sua conta**. Você mexe na sua cópia, sem risco de estragar nada aqui.

1. Abra [github.com/Unidunedev/estudos](https://github.com/Unidunedev/estudos), com a sua conta já conectada.
2. No canto de cima, à direita, clique em **Fork**.
3. Na tela seguinte, deixe tudo como está e clique em **Create fork**.
4. Pronto! Agora existe o `github.com/seu-username/estudos`. É nele que você vai trabalhar.

> **Já tinha feito o fork antes?** Abra o seu fork e clique em **Sync fork → Update branch**. Assim as missões mais novas aparecem na sua cópia.

### 2. Vá até a pasta da sua missão

No **seu fork**, confira se está na branch **`main`** (o botão com o nome da branch fica acima da lista de arquivos). Depois clique nas pastas, uma de cada vez:

```text
disciplinas → missoes → desafios → 13-gatinho → solucoes
```

Troque `13-gatinho` pela pasta da sua missão.

### 3. Crie o arquivo com a sua solução

1. Dentro de `solucoes`, clique em **Add file → Create new file**.
2. No nome do arquivo, escreva o **seu username, em minúsculas**, com a extensão da linguagem:

   | Linguagem  | Nome do arquivo          |
   | ---------- | ------------------------ |
   | C          | `seu-username.c`         |
   | Python     | `seu-username.py`        |
   | Java       | `seu-username.java`      |
   | JavaScript | `seu-username.js`        |
   | TypeScript | `seu-username.ts`        |
   | Dart       | `seu-username.dart`      |
   | Go         | `seu-username.go`        |

   Se o seu username é `MariaDev`, o arquivo em Python é `mariadev.py`.

3. Cole o seu código na área grande de texto.

### 4. Salve numa branch nova

1. Clique em **Commit changes...**
2. Na mensagem, escreva algo como `resolve missão do gatinho`.
3. Marque **Create a new branch for this commit** e deixe um nome como `missao-gatinho-seu-username`.
4. Clique em **Propose changes**.

### 5. Abra o Pull Request

1. O GitHub abre a tela **Comparing changes**. Confira o topo:
   - **base repository:** `Unidunedev/estudos` e **base:** `main`;
   - **head repository:** o seu fork e **compare:** a branch que você acabou de criar.
2. Clique em **Create pull request**.
3. No título, escreva a missão e a linguagem: `Missão 13 · Salve o gatinho · Python`.
4. Na descrição, conte com as suas palavras **como pensou no problema**, o que foi difícil e o que aprendeu. Pode ser curtinho.
5. Clique em **Create pull request** de novo. Enviado! 🎉

---

## Caminho B: pelo terminal

Faça o fork como no passo 1 do Caminho A e depois:

```bash
git clone https://github.com/SEU-USERNAME/estudos.git
cd estudos
git switch main
git switch -c missao-gatinho-seu-username
# crie o arquivo: disciplinas/missoes/desafios/13-gatinho/solucoes/seu-username.py
python scripts/testar.py disciplinas/missoes/desafios/13-gatinho/solucoes/seu-username.py
git add disciplinas/missoes/desafios/13-gatinho/solucoes/seu-username.py
git commit -m "resolve missão do gatinho"
git push -u origin missao-gatinho-seu-username
```

Depois do push, abra o seu fork no GitHub. Vai aparecer um botão **Compare & pull request**: clique e siga o passo 5 do Caminho A.

> No Windows, se `python` não funcionar, use `py`.

---

## Depois de enviar: o robô e a revisão

Alguns segundos depois de abrir o PR, um robô roda o seu programa com os testes da missão.

- ✅ **Verde:** passou nos testes! Agora alguém da liderança lê o seu código e comenta.
- ❌ **Vermelho:** calma, faz parte. Clique em **Details** para ver qual teste falhou, o que era esperado e o que o seu programa imprimiu.

### Como corrigir sem abrir outro PR

1. No seu fork, troque para a **branch do PR**.
2. Abra o seu arquivo em `solucoes/` e clique no **lápis ✏️**.
3. Corrija, clique em **Commit changes** e salve **na mesma branch**.

O PR se atualiza sozinho e o robô roda de novo.

### Os tropeços mais comuns

| O robô diz…                                      | O que fazer                                                                          |
| ------------------------------------------------ | ------------------------------------------------------------------------------------ |
| o nome do arquivo precisa ser o seu username     | Renomeie para o seu username **em minúsculas**, igual ao da conta que abriu o PR.    |
| a saída não bate, mas o programa "funciona"      | Tire perguntas como `Digite...`, use ponto nas casas decimais e confira o texto.     |
| erro no Java                                     | Use `class Main` **sem `public`** e `Locale.US` para imprimir decimais com ponto.    |
| a pasta não existe                               | Seu fork está desatualizado: **Sync fork → Update branch** e confira a branch `main`. |

---

Um café de cada vez. Um commit de cada vez. ☕💜

[Voltar ao cardápio das missões](README.md)
