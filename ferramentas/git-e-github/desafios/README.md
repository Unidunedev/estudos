# 🍽️ Desafios de Git e GitHub

Git não se corrige com entrada e saída: a prova é o seu **histórico** e os seus **Pull Requests**. Cada missão abaixo termina com algo que dá para ver no GitHub.

## 01 · O primeiro PR ⭐

1. Faça **fork** deste repositório e clone o **seu fork**.
2. Crie uma branch: `git switch -c solucao/primeiro-pr-seu-username`.
3. Resolva o [01 · Olá, mundo de C](../../../linguagens/c/desafios/01-ola-mundo/) (ou o primeiro desafio de qualquer linguagem).
4. Commit, push e **Pull Request** para o repositório original.

✅ Pronto quando: o robô deixar o PR verde.

## 02 · Commits que contam uma história ⭐⭐

Num projeto seu (pode ser novo), faça **pelo menos cinco commits pequenos**, cada um com uma mensagem no padrão:

```
feat: adiciona tela de login
fix: corrige soma do carrinho
docs: explica como rodar o projeto
```

✅ Pronto quando: `git log --oneline` contar o que aconteceu no projeto sem você precisar explicar.

## 03 · O conflito de propósito ⭐⭐

1. Crie duas branches a partir da `main`: `cardapio-cafe` e `cardapio-cha`.
2. Nas duas, mude **a mesma linha** do mesmo arquivo, de jeitos diferentes, e faça commit.
3. Faça merge de uma na `main` e depois tente fazer merge da outra.
4. Resolva o conflito no VS Code, escolhendo (ou juntando) as duas versões.

✅ Pronto quando: você conseguir explicar o que eram os `<<<<<<<`, `=======` e `>>>>>>>`.

## 04 · Revisão de verdade ⭐⭐⭐

Revise o PR de um colega neste repositório: rode a solução na sua máquina, deixe **um elogio específico** e **uma sugestão** (um nome de variável, um caso que faltou testar).

✅ Pronto quando: o comentário ajudar a pessoa a aprender algo, e não só disser "ficou bom".

---

Travou? O passo a passo com vídeos está no **[comece-por-aqui](https://github.com/Unidunedev/comece-por-aqui)**, e o capítulo [quando dá errado](https://github.com/Unidunedev/comece-por-aqui/blob/main/08-quando-da-errado.md) salva muita gente.

[⬅️ Git e GitHub](../README.md)
