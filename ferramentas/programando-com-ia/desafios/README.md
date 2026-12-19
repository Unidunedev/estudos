# 🤖 Desafios de Programando com IA

Aqui você não pede código para a IA: você **revisa** o código que ela escreveu. Cada trecho abaixo "funciona" no primeiro teste e esconde problemas. Encontre, explique e corrija **sozinho**. A resposta fica escondida no fim de cada desafio.

## 01 · A média que mente ⭐

Pediram à IA: *"uma função que calcula a média das notas de uma turma"*.

```python
def media(notas):
    total = 0
    for nota in notas:
        total += nota
    return total / len(notas)
```

Quais entradas quebram ou dão resultado errado? O que faltou no pedido?

<details>
<summary>Resposta</summary>

- Lista vazia: `len(notas)` é 0 e o programa quebra com divisão por zero.
- Notas que vieram de um formulário como **texto** (`"7"`) quebram a soma.
- Faltou dizer no pedido o que fazer com a lista vazia e de onde vêm as notas. Um bom pedido inclui os casos de borda.

</details>

## 02 · O login apressado ⭐⭐

Pediram à IA: *"uma rota de login rápida em Node.js"*.

```javascript
app.post("/login", async (req, res) => {
  const { email, senha } = req.body;
  const usuario = await db.query(
    `SELECT * FROM usuarios WHERE email = '${email}' AND senha = '${senha}'`,
  );
  if (usuario.rows.length > 0) {
    res.json({ ok: true, usuario: usuario.rows[0] });
  } else {
    res.status(401).json({ erro: "Senha incorreta para " + email });
  }
});
```

Liste **pelo menos quatro** problemas.

<details>
<summary>Resposta</summary>

1. **Injeção de SQL**: o e-mail e a senha entram direto no texto da consulta. Use consultas com parâmetros.
2. **Senha guardada e comparada em texto puro**: o banco deveria ter só o hash (Argon2 ou bcrypt), e a comparação usa a função da biblioteca.
3. **Devolve o usuário inteiro**, inclusive a senha e outros campos sensíveis.
4. **A mensagem de erro entrega que o e-mail existe** ("senha incorreta para..."). Use uma mensagem genérica.
5. **Sem limite de tentativas**: dá para testar milhares de senhas.

Veja a trilha [Segurança para devs](https://estudos.unidunedev.workers.dev/seguranca).

</details>

## 03 · O pacote que não existe ⭐⭐

A IA sugeriu instalar `npm install react-form-validator-pro` para validar um formulário. O que você confere **antes** de rodar esse comando?

<details>
<summary>Resposta</summary>

Se o pacote existe mesmo no npm, quem publica, quantos downloads tem, quando foi a última versão e se o repositório é real. IAs às vezes inventam nomes de pacotes, e pessoas mal-intencionadas publicam pacotes com esses nomes inventados. Muitas vezes, a própria linguagem ou o framework já resolve sem pacote nenhum.

</details>

## 04 · Do seu jeito ⭐⭐⭐

Escolha um desafio que você **já resolveu** neste repositório. Peça para uma IA resolver o mesmo enunciado e compare: o que ela fez melhor? O que fez pior? Ela passou nos testes (`python scripts/testar.py`)?

Conte o que descobriu na aba **Discussions** do repositório. Esse tipo de comparação é um ótimo material para a pasta.

---

[⬅️ Programando com IA](../README.md)
