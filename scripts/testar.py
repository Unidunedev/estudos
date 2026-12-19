"""
Testa as soluções dos desafios contra os arquivos da pasta testes/.

Uso:
  python scripts/testar.py linguagens/c/desafios/01-ola-mundo/solucoes/seu-username.c
  python scripts/testar.py --todas

Para cada desafio, roda a solução com cada testes/entradaN.txt e compara a
saída com testes/saidaN.txt (ignorando espaços no fim das linhas e linhas
vazias no final).

No GitHub Actions, a variável PR_AUTHOR faz o script conferir se o nome do
arquivo é o username de quem abriu o PR.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TEMPO_LIMITE = 5  # segundos por teste

# Extensões aceitas por pasta (vale o caminho mais específico).
# Pasta de linguagem aceita só a própria; disciplinas aceitam qualquer linguagem suportada.
LINGUAGENS_POR_PASTA = {
    "linguagens/c": {".c"},
    "linguagens/python": {".py"},
    "linguagens/java": {".java"},
    "linguagens/javascript": {".js"},
    "linguagens/typescript": {".ts"},
    "linguagens/dart": {".dart"},
    "linguagens/go": {".go"},
    "disciplinas": {".c", ".py", ".java", ".js", ".ts", ".dart", ".go"},
    "paradigmas": {".c", ".py", ".java", ".js", ".ts", ".dart", ".go"},
    # Terminal e Linux: a solução é um script de shell.
    "ferramentas/terminal-e-linux": {".sh"},
    "ferramentas/testes-e-depuracao": {".c", ".py", ".java", ".js", ".ts", ".dart", ".go"},
}
SUPORTADAS = {".c", ".py", ".java", ".js", ".ts", ".dart", ".go"}
IGNORAR = {".gitkeep", "README.md"}

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except AttributeError:
    pass


def normalizar(texto: str) -> list[str]:
    linhas = [linha.rstrip() for linha in texto.replace("\r\n", "\n").split("\n")]
    while linhas and linhas[-1] == "":
        linhas.pop()
    return linhas


def versao_do_node(node: str) -> tuple[int, int]:
    saida = subprocess.run([node, "--version"], capture_output=True, text=True).stdout
    numeros = re.findall(r"\d+", saida)
    return (int(numeros[0]), int(numeros[1])) if len(numeros) >= 2 else (0, 0)


def compilar(comando: list[str]) -> bool:
    """Compila uma vez antes dos testes e mostra os erros do compilador, se houver."""
    resultado = subprocess.run(comando, capture_output=True, text=True, cwd=RAIZ)
    if resultado.returncode != 0:
        print("   📋 erro de compilação:")
        mensagens = (resultado.stderr.strip() or resultado.stdout.strip()).splitlines()
        for linha in mensagens[:15]:
            print(f"      {linha}")
        return False
    return True


def preparar(arquivo: Path, pasta_tmp: Path) -> tuple[list[str] | None, str]:
    """Devolve o comando para executar a solução (ou None e a mensagem de erro)."""
    relativo = arquivo.resolve().relative_to(RAIZ).as_posix()
    if arquivo.suffix == ".py":
        return [sys.executable, str(arquivo)], ""

    if arquivo.suffix == ".sh":
        bash = shutil.which("bash")
        if not bash:
            return None, "não encontrei o bash. No Windows, use o Git Bash ou o WSL (veja ferramentas/terminal-e-linux/)."
        return [bash, relativo], ""

    if arquivo.suffix in {".js", ".ts"}:
        node = shutil.which("node")
        if not node:
            pasta = "javascript" if arquivo.suffix == ".js" else "typescript"
            return None, f"não encontrei o node. Veja linguagens/{pasta}/instalacao/ para instalar o Node.js."
        if arquivo.suffix == ".js":
            return [node, relativo], ""
        # O Node 22.6+ roda TypeScript direto, apagando os tipos (sem conferir).
        # A conferência de tipos fica com o editor e com o tsc (veja linguagens/typescript/).
        versao = versao_do_node(node)
        if versao < (22, 6):
            return None, "para rodar .ts direto é preciso o Node.js 22.6 ou mais novo. Veja linguagens/typescript/instalacao/."
        flags = ["--experimental-strip-types"] if versao < (23, 6) else []
        return [node, *flags, "--no-warnings", relativo], ""

    if arquivo.suffix == ".go":
        go = shutil.which("go")
        if not go:
            return None, "não encontrei o go. Veja linguagens/go/instalacao/ para instalar."
        executavel = pasta_tmp / ("programa.exe" if os.name == "nt" else "programa")
        if not compilar([go, "build", "-o", str(executavel), relativo]):
            return None, "não compilou. Veja a linha indicada (o Go também recusa variáveis e imports sem uso)."
        return [str(executavel)], ""

    if arquivo.suffix == ".dart":
        dart = shutil.which("dart")
        if not dart:
            return None, "não encontrei o dart. Veja linguagens/dart/instalacao/ (o Flutter já traz o Dart)."
        executavel = pasta_tmp / ("programa.exe" if os.name == "nt" else "programa")
        if not compilar([dart, "compile", "exe", relativo, "-o", str(executavel)]):
            return None, "não compilou. Corrija os erros acima (veja a linha indicada)."
        return [str(executavel)], ""

    if arquivo.suffix == ".java":
        java = shutil.which("java")
        if not java:
            return None, "não encontrei o java. Veja linguagens/java/instalacao/ para instalar o JDK."
        # Modo "arquivo único" (Java 11+): compila em memória e executa a primeira classe do arquivo.
        # Roda como um computador brasileiro (pt-BR), para a pegadinha da vírgula aparecer
        # igual no seu computador e no GitHub. Veja linguagens/java/material/02-tipos-e-variaveis.md
        return [java, "-Duser.language=pt", "-Duser.country=BR", relativo], ""

    compilador = shutil.which("gcc") or shutil.which("clang")
    if not compilador:
        return None, "não encontrei o gcc. Veja linguagens/c/instalacao/ para instalar."
    executavel = pasta_tmp / ("programa.exe" if os.name == "nt" else "programa")
    resultado = subprocess.run(
        [compilador, "-std=c17", "-Wall", "-Wextra", "-O0", relativo, "-o", str(executavel), "-lm"],
        capture_output=True,
        text=True,
        cwd=RAIZ,  # mensagens de erro com o caminho curto do arquivo
    )
    if resultado.stderr.strip():
        aviso = "erro de compilação" if resultado.returncode else "avisos do compilador"
        print(f"   📋 {aviso}:")
        for linha in resultado.stderr.strip().splitlines():
            print(f"      {linha}")
    if resultado.returncode != 0:
        return None, "não compilou. Corrija os erros acima (veja a linha indicada)."
    return [str(executavel)], ""


def testar(arquivo: Path, autor: str | None) -> bool:
    relativo = arquivo.resolve().relative_to(RAIZ).as_posix()
    print(f"\n🧪 {relativo}")

    partes = Path(relativo).parts
    if "solucoes" not in partes or partes.index("solucoes") != len(partes) - 2:
        print("   ❌ a solução precisa estar dentro da pasta solucoes/ de um desafio.")
        return False

    pasta = max(
        (p for p in LINGUAGENS_POR_PASTA if relativo.startswith(p + "/")),
        key=len,
        default=partes[0],
    )
    permitidas = LINGUAGENS_POR_PASTA.get(pasta, SUPORTADAS)
    if arquivo.suffix not in permitidas:
        print(f"   ❌ a pasta {pasta}/ aceita apenas: {', '.join(sorted(permitidas))}")
        return False

    nome = arquivo.stem
    if not re.fullmatch(r"[a-z0-9]([a-z0-9-]*[a-z0-9])?", nome):
        print("   ❌ o nome do arquivo precisa ser o seu username do GitHub, em minúsculas.")
        return False
    if autor and nome != autor.lower():
        print(f"   ❌ este PR é de @{autor}, então o arquivo deveria se chamar {autor.lower()}{arquivo.suffix}")
        return False

    desafio = arquivo.parent.parent
    entradas = sorted(
        (desafio / "testes").glob("entrada*.txt"),
        key=lambda p: int(re.sub(r"\D", "", p.stem) or 0),
    )
    if not entradas:
        print("   ⚠️ este desafio ainda não tem testes. Nada para conferir.")
        return True

    with tempfile.TemporaryDirectory() as tmp:
        comando, erro = preparar(arquivo, Path(tmp))
        if comando is None:
            print(f"   ❌ {erro}")
            return False

        passou = 0
        for entrada in entradas:
            numero = entrada.stem.replace("entrada", "")
            saida_esperada = entrada.with_name(f"saida{numero}.txt")
            texto_entrada = entrada.read_text(encoding="utf-8")
            try:
                execucao = subprocess.run(
                    comando,
                    input=texto_entrada,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=TEMPO_LIMITE,
                    cwd=RAIZ,
                )
            except subprocess.TimeoutExpired:
                print(f"   ❌ teste {numero}: demorou mais de {TEMPO_LIMITE}s. Será um laço infinito?")
                break  # se travou num teste, provavelmente trava em todos

            esperado = normalizar(saida_esperada.read_text(encoding="utf-8"))
            recebido = normalizar(execucao.stdout)
            if execucao.returncode != 0 and execucao.returncode is not None:
                erros = [
                    linha for linha in execucao.stderr.strip().splitlines()
                    if not linha.startswith("Picked up JAVA_TOOL_OPTIONS")
                ]
                if "error: compilation failed" in execucao.stderr:
                    print("   📋 erro de compilação:")
                    for linha in erros[:15]:
                        print(f"      {linha}")
                    print("   ❌ não compilou. Corrija os erros acima (veja a linha indicada).")
                    return False
                print(f"   ❌ teste {numero}: o programa encerrou com erro (código {execucao.returncode}).")
                for linha in erros[-6:]:
                    print(f"      {linha}")
                continue
            if recebido == esperado:
                passou += 1
                print(f"   ✅ teste {numero}")
            else:
                print(f"   ❌ teste {numero}: saída diferente da esperada")
                print("      entrada:  " + (" | ".join(normalizar(texto_entrada)) or "(nenhuma)"))
                print("      esperado: " + " | ".join(esperado))
                print("      recebido: " + (" | ".join(recebido) or "(nada)"))
                if [linha.replace(",", ".") for linha in recebido] == esperado:
                    print("      💡 Parece a pegadinha da vírgula! Use Locale.setDefault(Locale.US) no começo do main.")

        total = len(entradas)
        print(f"   {'🎉' if passou == total else '📊'} {passou}/{total} testes passaram")
        return passou == total


def main() -> int:
    argumentos = sys.argv[1:]
    autor = os.environ.get("PR_AUTHOR") or None

    if not argumentos or argumentos == ["--todas"]:
        arquivos = [
            p for p in RAIZ.glob("**/desafios/*/solucoes/*")
            if p.is_file() and p.name not in IGNORAR
        ]
        autor = None  # rodando tudo: não confere o autor
    else:
        arquivos = [Path(a) for a in argumentos]
        arquivos = [p for p in arquivos if p.name not in IGNORAR]

    if not arquivos:
        print("Nenhuma solução para testar. ☕")
        return 0

    resultados = []
    for arquivo in sorted(arquivos):
        if not arquivo.exists():
            print(f"\n❌ arquivo não encontrado: {arquivo}")
            resultados.append(False)
            continue
        resultados.append(testar(arquivo, autor))

    falhas = resultados.count(False)
    print()
    if falhas:
        print(f"💪 {falhas} solução(ões) ainda não passaram. Ajuste e faça um novo commit no mesmo PR!")
        return 1
    print("☕ Tudo certo!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
