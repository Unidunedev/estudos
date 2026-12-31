<p align="center">
  <img src="https://onboarding.unidunedev.workers.dev/favicon.svg" width="80" alt="" />
</p>

<h1 align="center">Estudos ☕</h1>

<p align="center">
  Onde a galera da <b>Unidunedev</b> aprende, pratica e ensina: uma pasta por linguagem ou matéria, com conteúdo, desafios e correção automática.
</p>

---

## 🗺️ Por onde começar

> Nunca usou Git? Faça primeiro o [comece-por-aqui](https://github.com/Unidunedev/comece-por-aqui). Para mandar suas soluções, você vai precisar de **fork** e **Pull Request**.

1. **[Fundamentos](fundamentos/)**: o que acontece quando um programa roda, linguagens compiladas e interpretadas, sintaxe e semântica. Leia antes de qualquer linguagem.
2. **[Lógica de programação](disciplinas/logica/)**: a base de tudo. Se está começando, comece por aqui.
3. **Escolha uma linguagem ou disciplina** e siga o roteiro do `README.md` dela. Na dúvida, veja as [profissões](profissoes/) para saber qual linguagem combina com a área que você quer.
   **Quer um projeto com história?** Veja as [Missões da Comunidade — Desafio 2](disciplinas/missoes/).
4. **Resolva os desafios** e mande sua solução por PR.

O repositório segue o mesmo mapa do **[Café de Estudos](https://estudos.unidunedev.workers.dev)**: lá ficam as aulas, aqui ficam os desafios com correção automática.

```
estudos/
├── fundamentos/      ← leitura: como a programação funciona
├── disciplinas/      ← matérias que valem para qualquer linguagem (lógica, algoritmos, missões)
├── linguagens/       ← uma pasta por linguagem (C, Python, Java, JavaScript, TypeScript, Dart, Go)
├── paradigmas/       ← jeitos de organizar o código (orientação a objetos, funcional)
├── ferramentas/      ← o dia a dia de um dev (Git, IA, terminal, testes)
├── bastidores/       ← como o sistema funciona por dentro (banco, segurança, arquitetura, design system)
├── profissoes/       ← cada área da tecnologia e o que estudar para ela
└── carreira/         ← o que você leva daqui: vitrine, inglês e plano de carreira
```

| Pasta | O que tem | Linguagens aceitas nos desafios |
|---|---|---|
| [`fundamentos/`](fundamentos/) | Como a programação funciona por baixo dos panos | — |
| [`disciplinas/logica/`](disciplinas/logica/) | Algoritmos, variáveis, condições, repetições, vetores e funções | Todas |
| [`disciplinas/algoritmos/`](disciplinas/algoritmos/) | Eficiência, busca, ordenação, pilhas, filas, dicionários e recursão | Todas |
| [`disciplinas/missoes/`](disciplinas/missoes/) | Desafio 2: histórias para construir pequenos projetos e aprender com outros alunos | Todas |
| [`linguagens/c/`](linguagens/c/) | Compilação, memória, ponteiros e structs | C |
| [`linguagens/python/`](linguagens/python/) | Do básico às classes, herança e ambientes virtuais | Python |
| [`linguagens/java/`](linguagens/java/) | JVM, tipos, classes, herança, interfaces e coleções | Java |
| [`linguagens/javascript/`](linguagens/javascript/) | A linguagem da web: arrays, funções, DOM e assíncrono | JavaScript |
| [`linguagens/typescript/`](linguagens/typescript/) | JavaScript com tipos: interfaces, generics e `strict` | TypeScript |
| [`linguagens/dart/`](linguagens/dart/) | A linguagem do Flutter: null safety, classes e o primeiro app | Dart |
| [`linguagens/go/`](linguagens/go/) | Simples e rápida: slices, erros como valores e goroutines | Go |
| [`paradigmas/orientacao-a-objetos/`](paradigmas/orientacao-a-objetos/) | Classes, encapsulamento, herança, polimorfismo e modelagem | Todas |
| [`paradigmas/programacao-funcional/`](paradigmas/programacao-funcional/) | Função pura, imutabilidade, `map`/`filter`/`reduce`, composição e erro como valor | Todas |
| [`ferramentas/git-e-github/`](ferramentas/git-e-github/) | Commits, branches, PRs e conflitos | — (a prova é o seu PR) |
| [`ferramentas/programando-com-ia/`](ferramentas/programando-com-ia/) | Usar IA sem terceirizar o raciocínio, SDD, contexto, agentes e revisão | — (exercícios de revisão) |
| [`ferramentas/terminal-e-linux/`](ferramentas/terminal-e-linux/) | Navegar, filtrar com canos, permissões, processos, scripts e SSH | Shell (`.sh`, com bash) |
| [`ferramentas/testes-e-depuracao/`](ferramentas/testes-e-depuracao/) | Testes automatizados, casos de borda, dublês, depuração científica, TDD e CI | Todas (desafios de caça ao bug) |
| [`bastidores/banco-de-dados-e-sql/`](bastidores/banco-de-dados-e-sql/) | Tabelas, `SELECT`, `JOIN` e modelagem | — |
| [`bastidores/seguranca-para-devs/`](bastidores/seguranca-para-devs/) | Senhas, segredos, injeção, XSS e o OWASP Top 10 | — |
| [`bastidores/arquitetura-de-software/`](bastidores/arquitetura-de-software/) | Acoplamento, camadas, monolito x serviços, cache, consistência e ADR | — (projeto e defesa) |
| [`bastidores/design-system/`](bastidores/design-system/) | Tokens, componentes, estados, acessibilidade e documentação | — (revisão em dupla) |
| [`profissoes/`](profissoes/) | Front-end, back-end, mobile, QA, DevOps, cibersegurança, engenharia de IA... | — |
| [`carreira/carreira-e-graduacao/`](carreira/carreira-e-graduacao/) | O mercado hoje, graduação, ser engenheiro, as profissões da IA e o plano de 6 meses | — (revisão da galera) |
| [`carreira/linkedin-e-portfolio/`](carreira/linkedin-e-portfolio/) | Título, Sobre, competências, GitHub como portfólio, currículo e abordagem | — (revisão em dupla) |
| [`carreira/ingles-para-devs/`](carreira/ingles-para-devs/) | Ler documentação, entender erro, escrever commit e PR, reunião e entrevista | — (prática em inglês) |

> "Todas" = C, Python, Java, JavaScript, TypeScript, Dart e Go. A pasta de **Terminal e Linux** é a exceção: lá a solução é um script de shell (`.sh`), rodado com bash — no Windows, use o Git Bash ou o WSL.

Cada linguagem tem um **`sobre.md`**: história, como ela roda, onde é usada no mercado, frameworks, trilhas de carreira e o que os cursos raramente contam.

> 💡 **Linguagem ou disciplina?** "Quero aprender C" → `linguagens/`. "Tenho prova de lógica" → `disciplinas/`. Os desafios de uma linguagem aceitam só ela; os de disciplina e de paradigma aceitam qualquer linguagem suportada.

> 🧭 Quer saber **o que estudar para seguir uma carreira** (front-end, back-end, mobile...)? Veja a pasta [`profissoes/`](profissoes/).

> 🛍️ Já está pensando no mercado? A pasta [`carreira/`](carreira/) é o "para viagem": o que mudou no mercado com a IA, se vale fazer graduação, como montar a vitrine (LinkedIn e portfólio) e o inglês que o trabalho pede.

## 🧩 Como cada pasta funciona

Todas seguem o mesmo formato. Aprendeu uma, sabe usar todas:

```
linguagens/c/
├── README.md              ← roteiro: o que aprender e em que ordem
├── instalacao/            ← como instalar o que for preciso (Windows e Mac)
├── material/              ← explicações e resumos (escritos pela galera também!)
└── desafios/
    └── 01-ola-mundo/
        ├── README.md      ← enunciado, nível e dicas
        ├── testes/        ← entrada1.txt e saida1.txt (usados na correção automática)
        └── solucoes/
            ├── ana-dev.c  ← um arquivo por pessoa
            └── joaodev.c
```

## 🚀 Enviando sua solução

> **Primeira vez?** O [passo a passo das missões](disciplinas/missoes/COMO-ENVIAR.md) mostra o caminho inteiro pelo navegador, sem terminal: fork, arquivo e Pull Request.

1. Faça **fork** deste repositório e clone o **seu fork**.
2. Crie uma branch: `git switch -c solucao/c-01-seu-username`
3. Crie o arquivo na pasta `solucoes/` do desafio, com o **seu username do GitHub em minúsculas**:
   ```
   linguagens/c/desafios/01-ola-mundo/solucoes/seu-username.c
   ```
4. Teste na sua máquina (veja abaixo).
5. Commit, push e **Pull Request**.

Um robô roda a sua solução com os testes do desafio. ✅ verde, passou! ❌ vermelho? Clique em **Details** para ver qual teste falhou e o que era esperado.

### Testando antes de enviar

Com o Python instalado (e a linguagem da sua solução), na pasta do repositório:

```bash
python scripts/testar.py linguagens/c/desafios/01-ola-mundo/solucoes/seu-username.c
```

> No Windows, se `python` não funcionar, use `py`.

## 🤝 A dinâmica da galera

### Três papéis

Cada um sobe no seu ritmo:

| Papel | O que faz | Exemplo de contribuição |
|---|---|---|
| 🌱 **Aprendiz** | Resolve desafios | `solucoes/seu-username.c` |
| ⚔️ **Colaborador** | Escreve material ou cria desafios novos | um resumo sobre ponteiros, um desafio ⭐⭐ |
| 🛡️ **Mentor** | Revisa os PRs de uma pasta e ajuda quem travou | comentários e aprovações |

### 📅 Desafio da semana

- **Segunda:** sai o desafio da semana no grupo.
- **Até domingo:** todo mundo manda sua solução por PR.
- **Domingo:** destacamos 2 ou 3 soluções com ideias interessantes. Não é ranking: é para aprender com jeitos diferentes de pensar.

### 💬 Dúvida vira material

Travou? Pergunte na aba **Discussions** deste repositório (ou no grupo). Quando uma explicação ficar boa, transforme ela num arquivo da pasta `material/` com um PR. Quem pergunta e quem responde estão, juntos, criando conteúdo para os próximos.

### 📜 Combinados

1. **Tente sozinho primeiro.** Olhe as soluções dos colegas **depois** de mandar a sua: aí sim, compare e aprenda.
2. **IA para entender, não para resolver.** Pedir para a IA explicar um erro: ✅. Pedir a solução pronta: ❌.
3. **Nada de trabalhos avaliados da faculdade aqui.** Os desafios são para praticar o conteúdo, não para resolver lista que vale nota.
4. **Gentileza nas revisões.** Todo mundo aqui está aprendendo.

## ✨ Quer contribuir com conteúdo?

Veja o [CONTRIBUTING.md](CONTRIBUTING.md): como propor desafios, escrever material e até criar uma pasta nova.

---

<p align="center">Feito com café, código e vontade de aprender 💜</p>
