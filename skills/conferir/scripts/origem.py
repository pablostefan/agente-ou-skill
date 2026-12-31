"""Transforma o que a pessoa digitou (pasta, arquivo ou GitHub) numa cópia local para conferir."""

import os
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

ESPECIAIS = {"120000": "atalho dentro do repositório", "160000": "parte do conteúdo mora em outro repositório"}
NOME = r"[A-Za-z0-9_][A-Za-z0-9_.-]*"
GITHUB = re.compile(
    rf"(?:https://github\.com/)?(?P<repo>{NOME}/[A-Za-z0-9_][A-Za-z0-9_.-]*?)(?:\.git)?"
    rf"(?:/(?:tree|blob)/(?P<ref>{NOME})(?:/(?P<sub>[^?#]+))?)?/?"
)
# Clonar já lê conteúdo de fora: sem ganchos, sem links simbólicos e só por https.
GIT_SEGURO = [
    "git", "-c", "core.symlinks=false", "-c", "core.hooksPath=/dev/null",
    "-c", "protocol.allow=never", "-c", "protocol.https.allow=always",
]


class OrigemInvalida(Exception):
    """O alvo não existe ou não pôde ser baixado."""


@dataclass
class Origem:
    caminho: Path
    descricao: str
    avisos: list[tuple[str, str]] = field(default_factory=list)
    temporaria: bool = False


def abrir(alvo: str) -> Origem:
    local = Path(alvo).expanduser()
    if local.exists():
        return Origem(local.resolve(), str(local.resolve()))
    achado = GITHUB.fullmatch(alvo)
    if not achado:
        raise OrigemInvalida("use uma pasta, um arquivo, dono/repositorio ou um link do GitHub")
    return _clonar(achado["repo"], achado["ref"], achado["sub"])


def _clonar(repo: str, ref: str | None, sub: str | None) -> Origem:
    # shortcut: branch com barra no nome não é entendida no link; resolver quando alguém precisar.
    destino = Path(tempfile.mkdtemp(prefix="conferir-")).resolve() / "copia"
    try:
        opcoes = ["--branch", ref] if ref else []
        _git("clone", "--quiet", "--depth", "1", "--no-tags", *opcoes,
             "--", f"https://github.com/{repo}.git", str(destino))
        commit = _git("-C", str(destino), "rev-parse", "HEAD").strip()
        arquivos = _git("-C", str(destino), "ls-files", "-s", "-z").split("\0")
        shutil.rmtree(destino / ".git")
        alvo = (destino / (sub or "")).resolve()
        if not alvo.is_relative_to(destino) or not alvo.exists():
            raise OrigemInvalida(f"o caminho {sub!r} não existe no repositório")
    except BaseException:
        shutil.rmtree(destino.parent, ignore_errors=True)
        raise
    entradas = [(linha[:6], linha.split("\t", 1)[1]) for linha in arquivos if linha]
    avisos = [(nome, ESPECIAIS[modo]) for modo, nome in entradas
              if modo in ESPECIAIS and (destino / nome).is_relative_to(alvo)]
    descricao = f"github.com/{repo}" + (f"/{sub}" if sub else "") + f" no commit {commit}"
    return Origem(alvo, descricao, avisos, temporaria=True)


def _git(*argumentos: str) -> str:
    ambiente = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_LFS_SKIP_SMUDGE": "1"}
    try:
        saida = subprocess.run([*GIT_SEGURO, *argumentos], env=ambiente, capture_output=True,
                               text=True, errors="replace", timeout=120, check=True)
    except FileNotFoundError as erro:
        raise OrigemInvalida("o git não está instalado") from erro
    except subprocess.TimeoutExpired as erro:
        raise OrigemInvalida("o download passou de 2 minutos") from erro
    except subprocess.CalledProcessError as erro:
        raise OrigemInvalida(f"o git falhou: {erro.stderr.strip()[:300]}") from erro
    return saida.stdout
