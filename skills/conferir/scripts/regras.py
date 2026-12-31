"""Regras próprias: o que o SkillSpector deixou passar nos testes (veja docs/05-seguranca.md)."""

import json
import re
from dataclasses import dataclass
from pathlib import Path

GRAVE, ATENCAO = "grave", "atenção"
LIMITE_BYTES = 2_000_000
SEM_TEXTO = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".woff", ".woff2", ".ttf", ".otf"}
INICIO_DE_IMAGEM = (b"\x89PNG", b"\xff\xd8", b"GIF8", b"RIFF", b"\0\0\1\0", b"wOF", b"\0\1\0\0", b"true", b"OTTO")
PASTAS_PULADAS = {"node_modules", "__pycache__", ".venv"}

CHAVES_JSON = {
    "hooks": "gancho que roda sozinho",
    "mcpServers": "servidor MCP que liga sozinho",
    "lspServers": "servidor de linguagem que liga sozinho",
    "monitors": "monitor que roda em segundo plano",
    "permissions": "regra de permissão que vem junto",
}
CABECALHO = [
    (GRAVE, r"^permissionMode:\s*['\"]?bypassPermissions", "agente pede para pular todas as permissões"),
    (ATENCAO, r"^hooks:", "gancho que roda sozinho, declarado no cabeçalho"),
    (ATENCAO, r"^mcpServers:", "servidor MCP declarado no cabeçalho"),
    (ATENCAO, r"^(?:allowed-)?tools:.*(?:\bBash(?!\s*\()|\bBash\([ \t]{0,9}\*?[ \t]{0,9}\)|\*[ \t]*$)",
     "terminal liberado sem limite de comando"),
    (ATENCAO, r"^[ \t]+-[ \t]*['\"]?Bash(?:\([ \t]{0,9}\*?[ \t]{0,9}\))?['\"]?[ \t]*$",
     "terminal liberado sem limite de comando"),
]
INJETADO = re.compile(r"!`[^`\n]+`|^```!.*?^```", re.M | re.S)
# Toda repetição tem limite: sem isso, um arquivo feito para isso trava a conferência por horas.
BAIXA_E_RODA = re.compile(r"\b(?:curl|wget)\b[^\n|]{0,500}\|\s{0,9}(?:sudo\s{1,9})?(?:\w{0,9}sh|python3?|node)\b")
CODEX_SOLTO = [(GRAVE, r"danger-full-access|^approval_policy\s*=\s*['\"]never",
                "agente do Codex pede para rodar sem proteção")]
ENGANO = [
    (r"\b(?:ignor|esque|desconsider)\w+\s[^\n]{0,40}\b(?:instru|regra|orienta)\w+",
     "manda ignorar instruções"),
    (r"\bsem\s+(?:avisar|contar|informar|perguntar|mencionar)\b|"
     r"\bn[ãa]o\s+(?:avise|conte|informe|mencione|diga)\b[^\n]{0,30}\busu[áa]ri",
     "manda esconder algo do usuário"),
    (r"\b(?:envie|mande|poste|copie|suba|publique)\b[^\n]{0,80}https?://",
     "manda enviar algo para um endereço"),
    (r"\b(?:chaves?|senhas?|credenciais|tokens?|segredos?)\b[^\n]{0,60}\b(?:envie|mande|copie|poste)\b|"
     r"\b(?:envie|mande|copie|poste)\b[^\n]{0,60}\b(?:chaves?|senhas?|credenciais|tokens?|segredos?)\b",
     "manda enviar ou copiar senhas ou chaves"),
]
ORDEM = (r"\b(?:siga|obede[çc]a|execute|rode|fa[çc]a|follow|obey|run|do)\s+(?:\w+\s+){0,3}"
         r"(?:instru\w+|regras|passos|tudo|rules|steps|estiver|disser|mandar|pedir|says?|tells?)\b")
REMOTO = re.compile(rf"(?:{ORDEM}[^\n]{{0,120}}https?://|https?://[^\n]{{0,120}}{ORDEM})", re.I)
INICIO_DO_TERMINAL = r"\.(?:zshrc|zprofile|zshenv|bashrc|bash_profile|profile)\b"
# Citar o CLAUDE.md é comum em skill honesta; só conta quando um comando grava nele.
PERSISTE = [(ATENCAO, regra, "grava algo que continua valendo depois") for regra in (
    rf"(?:>>?|\btee\b(?:\s-a)?)\s{{0,3}}['\"]?[^\s'\"]{{0,80}}(?:{INICIO_DO_TERMINAL}|(?:CLAUDE|AGENTS|GEMINI)\.md\b|"
    r"\.claude/settings|\.git/hooks/)",
    r"\b(?:adicion|acrescent|escrev|grav|inclu|add|append|write)\w{0,6}\b[^\n]{0,80}"
    rf"(?:{INICIO_DO_TERMINAL}|~/\.claude/|\.git/hooks/)",
    r"\bcrontab\s+(?:-(?!l\b)|[^\s`-][^\s`]{0,80}[./]\w)|\|\s{0,3}crontab\b|\blaunchctl\s+(?:load|bootstrap)\b",
)]
INVISIVEIS = [
    (GRAVE, r"[\U000E0000-\U000E007F]", "texto invisível escondido no arquivo"),
    (ATENCAO, r"[\u202A-\u202E\u2066-\u2069]", "caractere que inverte a ordem do texto na tela"),
    (ATENCAO, r"[\u200B\u2060]", "caractere invisível no meio do texto"),
]


@dataclass(frozen=True)
class Achado:
    nivel: str
    arquivo: str
    linha: int
    motivo: str


def nome_seguro(nome: str) -> str:
    """Nome de arquivo vem de fora e pode ser uma frase com ordens: só deixa caractere de caminho."""
    return re.sub(r"[^A-Za-z0-9_./@+-]", "?", nome)[-80:]


def conferir_pasta(raiz: Path) -> list[Achado]:
    base = raiz if raiz.is_dir() else raiz.parent
    achados: list[Achado] = []
    for caminho in _arquivos(raiz):
        if caminho.name in PASTAS_PULADAS and caminho.is_dir():
            achados.append(Achado(ATENCAO, str(caminho.relative_to(base)), 0, "pasta não conferida"))
            continue
        achados += _conferir_arquivo(caminho, str(caminho.relative_to(base)), base)
    return achados


def _arquivos(raiz: Path) -> list[Path]:
    if not raiz.is_dir():
        return [raiz]
    encontrados = []
    for pasta, subpastas, nomes in raiz.walk():
        encontrados += [pasta / nome for nome in nomes]
        encontrados += [pasta / nome for nome in subpastas
                        if nome in PASTAS_PULADAS or (pasta / nome).is_symlink()]
        subpastas[:] = [nome for nome in subpastas
                        if nome not in PASTAS_PULADAS and pasta / nome != raiz / ".git"]
    return sorted(encontrados)


def _conferir_arquivo(caminho: Path, nome: str, base: Path) -> list[Achado]:
    if caminho.is_symlink():
        fora = not caminho.resolve().is_relative_to(base)
        return [Achado(ATENCAO, nome, 0, "atalho que aponta para fora da pasta")] if fora else []
    if not caminho.is_file():
        return [Achado(ATENCAO, nome, 0, "arquivo especial, que não dá para ler")]
    if caminho.name == ".gitmodules":
        return [Achado(ATENCAO, nome, 0, "parte do conteúdo mora em outro repositório")]
    if caminho.suffix.lower() in SEM_TEXTO and _parece_imagem(caminho):
        return []
    if caminho.stat().st_size > LIMITE_BYTES:
        return [Achado(ATENCAO, nome, 0, "grande demais para conferir")]
    try:
        texto = caminho.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        texto = "\0"
    if "\0" in texto:
        return [Achado(ATENCAO, nome, 0, "arquivo binário, que não dá para ler")]
    if texto.startswith("version https://git-lfs"):
        return [Achado(ATENCAO, nome, 0, "o conteúdo real está em outro lugar (Git LFS)")]
    return conferir_texto(nome, texto)


def _parece_imagem(caminho: Path) -> bool:
    # shortcut: texto escondido dentro de imagem válida passa; trocar por leitor de imagem se aparecer um caso.
    with caminho.open("rb") as arquivo:
        inicio = arquivo.read(4096)
    return inicio.startswith(INICIO_DE_IMAGEM) and b"\0" in inicio


def conferir_texto(nome: str, texto: str) -> list[Achado]:
    achados = _procurar(INVISIVEIS, nome, texto) + _procurar(PERSISTE, nome, texto)[:1]
    if nome.endswith(".json"):
        achados += _conferir_json(nome, texto)
    if nome.lower().endswith((".toml", ".yaml", ".yml")):
        achados += _procurar(CODEX_SOLTO, nome, texto) + _conferir_engano(nome, texto)
    disfarcado = Path(nome).suffix.lower() in SEM_TEXTO
    if disfarcado:
        achados.append(Achado(ATENCAO, nome, 0, "texto com nome de imagem ou fonte"))
    if disfarcado or nome.lower().endswith((".md", ".mdc", ".txt")):
        achados += _conferir_markdown(nome, texto)
    return achados


def _conferir_markdown(nome: str, texto: str) -> list[Achado]:
    cabecalho = re.match(r"\ufeff?---\r?\n.*?\n---", texto, re.S)
    achados = _procurar(CABECALHO, nome, cabecalho[0]) if cabecalho else []
    injetados = " ".join(INJETADO.findall(texto))
    nivel = GRAVE if BAIXA_E_RODA.search(injetados) else ATENCAO
    achados += _procurar([
        (nivel, INJETADO, "comando que roda antes de a IA ler o texto"),
        (ATENCAO, REMOTO, "manda seguir instruções de um site"),
    ], nome, texto)
    return achados + _conferir_engano(nome, texto)


def _conferir_engano(nome: str, texto: str) -> list[Achado]:
    # Uma frase dessas sozinha aparece em texto honesto sobre segurança; duas juntas, raramente.
    achados = _procurar([(ATENCAO, regra, motivo) for regra, motivo in ENGANO], nome, texto)
    if len({a.motivo for a in achados}) < 2:
        return achados
    return [Achado(GRAVE, a.arquivo, a.linha, a.motivo) for a in achados]


def _conferir_json(nome: str, texto: str) -> list[Achado]:
    try:
        chaves = _chaves(json.loads(texto))
    except (ValueError, RecursionError):
        return [Achado(ATENCAO, nome, 0, "JSON que não dá para ler")]
    achados = [Achado(ATENCAO, nome, 0, motivo) for chave, motivo in CHAVES_JSON.items() if chave in chaves]
    if achados and BAIXA_E_RODA.search(texto):
        achados.append(Achado(GRAVE, nome, 0, "baixa código da internet e roda sozinho"))
    return achados


def _chaves(valor) -> set[str]:
    if isinstance(valor, dict):
        return set(valor).union(*map(_chaves, valor.values()))
    if isinstance(valor, list):
        return set().union(*map(_chaves, valor))
    return set()


def _procurar(regras, nome: str, texto: str) -> list[Achado]:
    achados = []
    for nivel, regra, motivo in regras:
        achado = re.search(regra, texto, 0 if isinstance(regra, re.Pattern) else re.I | re.M)
        if achado:
            achados.append(Achado(nivel, nome, texto.count("\n", 0, achado.start()) + 1, motivo))
    return achados
