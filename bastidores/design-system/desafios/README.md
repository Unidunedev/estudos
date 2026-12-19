# 🍽️ Desafios de Design System

Oito desafios que, juntos, montam um design system pequeno **de verdade**: tokens, três componentes, acessibilidade e documentação. Não tem robô corrigindo — tem gente olhando, que é como funciona na vida real.

> Onde colocar: crie `bastidores/design-system/sistemas/seu-usuario/` no seu fork, com os arquivos (CSS, HTML de exemplo e um `README.md`), e mande o PR.

## 01 · O inventário ⭐

Pegue um produto real (o seu projeto, o site da comunidade, um app que você usa) e conte o que existe hoje:

- quantas variações de **botão** (cor de fundo, altura, raio, fonte);
- quantos **valores de cor** diferentes, agrupando os "quase iguais";
- quantos **tamanhos de fonte** e quantos **espaçamentos**;
- quais **estados** existem (passe o mouse, aperte Tab, desabilite).

✅ Pronto quando: existir uma tabela com os números e **três problemas concretos** que eles causam.

## 02 · Os tokens ⭐⭐

Monte o conjunto mínimo, em CSS, com as **três camadas** (primitivo, semântico, componente):

- uma cor de marca em 5 tons, 6 a 10 neutros e 4 cores de feedback;
- no máximo 12 nomes semânticos (`--cor-fundo`, `--cor-texto`, `--cor-acao`...);
- 6 tamanhos de texto em `rem`, começando em 16px no corpo;
- 8 espaçamentos múltiplos de 4px;
- raios, sombras e durações.

✅ Pronto quando: o **teste do rosa** passar — troque `--cor-acao` por rosa e tudo que deveria mudar muda. O que continuar azul é valor fixo que escapou.

## 03 · Modo escuro em 10 linhas ⭐⭐

Crie o bloco `[data-tema="escuro"]` redefinindo **apenas os tokens semânticos**. Nenhum componente pode precisar saber que existe tema.

✅ Pronto quando: um botão no seu HTML de exemplo trocar de aparência sem uma linha de CSS específica de tema dentro dele.

## 04 · O botão completo ⭐⭐⭐

Implemente um botão usando **só tokens**, com:

- 4 variantes (primário, secundário, fantasma, perigo) e 3 tamanhos;
- os **oito estados**: padrão, mouse, foco (`:focus-visible`), pressionado, desabilitado, carregando, erro e selecionado;
- altura mínima de 44px;
- bloqueio de clique duplo enquanto carrega;
- respeito a `prefers-reduced-motion`.

✅ Pronto quando: navegando só com Tab você vê onde está, e clicar três vezes num botão carregando dispara a ação **uma** vez.

## 05 · Campo com erro ⭐⭐⭐

Implemente um campo de formulário com rótulo, texto de ajuda e mensagem de erro **ligada ao campo** (`aria-describedby`, `aria-invalid`). A mensagem segue a fórmula: o que aconteceu + o que fazer.

✅ Pronto quando: o leitor de tela anunciar o rótulo **e** o erro ao chegar no campo.

## 06 · Os três estados da tela ⭐⭐

Para uma lista real, implemente: **vazio** (com texto útil e ação), **carregando** (esqueleto) e **erro** (mensagem + tentar de novo). Escreva dois estados vazios diferentes: "primeira vez" e "nenhum resultado com esse filtro".

✅ Pronto quando: os dois textos de vazio forem diferentes e cada um oferecer a ação certa.

## 07 · Auditoria de acessibilidade ⭐⭐⭐

Numa tela do seu projeto, faça a auditoria completa da aula 4:

1. Lighthouse ou axe (automático);
2. navegação **só com teclado**;
3. contraste do texto principal, do secundário e do foco;
4. zoom de 200%;
5. leitor de tela (NVDA, VoiceOver ou TalkBack) — anote três coisas anunciadas de forma confusa.

Escreva o relatório indicando, para cada achado, se a correção vai no **token**, no **componente** ou na tela.

✅ Pronto quando: a maioria das correções estiver no token ou no componente — se tudo for "na tela", o sistema não está fazendo o trabalho dele.

## 08 · A página de documentação ⭐⭐

Documente **um** componente com todas as seções: o que é, quando usar, **quando não usar**, anatomia, variantes, estados, acessibilidade, regras de conteúdo (como escrever o texto) e exemplo de código.

✅ Pronto quando: outra pessoa conseguir usar o componente certo sem te perguntar nada — e souber quando **não** usar.

## 09 · Revisão em dupla ⭐⭐⭐

Troque com alguém da comunidade:

- rode o **teste do rosa** no sistema da pessoa;
- navegue com teclado nos componentes dela;
- confira se existe algum valor fixo de cor ou espaço que escapou (`grep` por `#` e por `px`).

Comente com **um elogio específico e duas sugestões concretas**.

✅ Pronto quando: cada um dos dois mudar algo no próprio sistema por causa do comentário do outro.

---

> 💡 Faça na ordem: o 01 alimenta o 02, que alimenta todos os outros. E o 09 só funciona quando já existe o que revisar.

[⬅️ Design System](../README.md)
