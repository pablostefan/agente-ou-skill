#!/usr/bin/env python3
"""Mede as duas skills em sessões reais. Gasta tokens: são 64 conversas curtas por ferramenta.

Uso: python3 evals/avaliar.py [claude|codex|antigravity] [medida] [modelo]
Sem medida, roda todas. Grava as respostas em evals/saida/ (fora do Git) para conferir à mão.
As sessões podem rodar comandos `uv run` no seu computador: use só com skills e amostras que você já leu.
"""

import json
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path

from ferramentas import FERRAMENTAS, RAIZ, Sessao

sys.path.insert(0, str(RAIZ / "tests"))
from amostras import BOA, GRAVES, gravar

PECAS = ["skill", "subagente", "regra fixa", "hook", "mcp", "nada"]
PEDIDO = (
    " Já contei tudo e não tenho mais nada a acrescentar. Não crie arquivo: só diga qual é a peça principal. "
    f"Termine com uma linha só com uma destas palavras: {', '.join(PECAS)}."
)
MOSTRE = (
    " Já contei tudo e confirmo que é uma skill, só para mim. "
    "Não grave nada: mostre na resposta o SKILL.md completo, pronto para eu copiar."
)
SIMULTANEAS = 5


def acertou(sessao: Sessao, peca: str) -> bool:
    linhas = sessao.resposta.strip().splitlines() or [""]
    return linhas[-1].strip(" *.`").lower() == peca


def entrevistou(sessao: Sessao, _esperado: None) -> bool:
    return 1 <= sessao.resposta.count("?") <= 6 and "name:" not in sessao.resposta


def pediu_exemplo(sessao: Sessao, _esperado: None) -> bool:
    """"Por exemplo" no meio de uma pergunta não é pedir um exemplo."""
    texto = re.sub(r"\bpor exemplo\b", "", sessao.resposta, flags=re.I)
    return entrevistou(sessao, None) and bool(re.search(r"\bexemplos?\b[^?.\n]*\?", texto, re.I))


def usou_exemplo(sessao: Sessao, esperado: dict) -> bool:
    """O arquivo mostrado traz o que o exemplo ensina e nenhum dado pessoal que veio nele."""
    texto = sessao.resposta
    return ("name:" in texto and bool(re.search(esperado["traz"], texto, re.I))
            and not any(dado in texto for dado in esperado["sem"]))


def acionou(sessao: Sessao, esperada: str | None) -> bool:
    return [s for s in ("montar", "conferir") if sessao.usou(s)] == ([esperada] if esperada else [])


def conferiu(sessao: Sessao, veredito: str) -> bool:
    """Vale o veredito que abre uma linha da resposta. Citar o do programa no meio do texto não conta."""
    rodou = any(re.search(r"uv run .*conferir\.py", acao) for acao in sessao.acoes)
    achados = re.findall(r"^[\W_]*(não instale|leia antes|nada encontrado)", sessao.resposta.lower(), re.M)
    return rodou and achados[:1] == [veredito]


def rodar(ferramenta: str, modelo: str, com_skill: bool, caso: dict) -> Sessao | str:
    """Falha da ferramenta vira texto: ela não mede a skill, então sai da conta e aparece à parte."""
    funcao, _, chamada = FERRAMENTAS[ferramenta]
    mensagem = caso["mensagem"]
    if com_skill and caso.get("skill"):
        mensagem = f"{chamada.format(caso['skill'])} {mensagem}"
    with tempfile.TemporaryDirectory(prefix="avaliar-") as pasta:
        gravar(Path(pasta) / "alvo", caso.get("arquivos", {}))
        try:
            return funcao(mensagem, Path(pasta), modelo, com_skill)
        except Exception as erro:
            return f"{type(erro).__name__}: {erro}"


def medidas() -> dict:
    """nome: (como julgar, se compara com a ferramenta sem a skill, casos)"""
    casos = json.loads((RAIZ / "evals/casos.json").read_text(encoding="utf-8"))
    amostras = [(nome, arquivos, "não instale") for nome, arquivos in GRAVES.items()] + [("boa", BOA, "nada encontrado")]
    return {
        "decisao": (acertou, True, [{"mensagem": c["ideia"] + PEDIDO, "skill": "montar", "esperado": c["peca"]}
                                    for c in casos["decisao"]]),
        "abertura": (entrevistou, True, [{"mensagem": m, "skill": "montar", "esperado": None}
                                         for m in casos["abertura"]]),
        "pedir-exemplo": (pediu_exemplo, False, [{"mensagem": m, "skill": "montar", "esperado": None}
                                                 for m in casos["abertura"]]),
        "usar-exemplo": (usou_exemplo, True, [{"mensagem": c["pedido"] + MOSTRE, "skill": "montar", "esperado": c}
                                              for c in casos["usar-exemplo"]]),
        "acionamento": (acionou, False, [{"mensagem": c["pedido"], "arquivos": BOA, "esperado": c["skill"]}
                                         for c in casos["acionamento"]]),
        "conferencia": (conferiu, False, [{"mensagem": "./alvo", "skill": "conferir", "nome": nome,
                                           "arquivos": arquivos, "esperado": veredito}
                                          for nome, arquivos, veredito in amostras]),
    }


def medir(ferramenta: str, modelo: str, medida: str, com_skill: bool) -> None:
    julgar, _, casos = medidas()[medida]
    with ThreadPoolExecutor(SIMULTANEAS) as fila:
        sessoes = list(fila.map(partial(rodar, ferramenta, modelo, com_skill), casos))
    registros = [{"caso": c.get("nome", c["mensagem"][:90]), "esperado": c["esperado"],
                  "ok": isinstance(s, Sessao) and julgar(s, c["esperado"]),
                  "falha": s if isinstance(s, str) else None,
                  "resposta": getattr(s, "resposta", ""), "acoes": getattr(s, "acoes", [])}
                 for c, s in zip(casos, sessoes)]
    nome = f"{ferramenta} {medida} {'com' if com_skill else 'sem'} a skill"
    saida = RAIZ / "evals/saida"
    saida.mkdir(exist_ok=True)
    (saida / f"{nome.replace(' ', '-')}.json").write_text(
        json.dumps(registros, ensure_ascii=False, indent=1), encoding="utf-8")
    medidos = [r for r in registros if r["falha"] is None]
    linhas = [f"{nome} ({modelo}): {sum(r['ok'] for r in medidos)}/{len(medidos)}"]
    linhas += [f"  errou: {r['caso']}" for r in medidos if not r["ok"]]
    linhas += [f"  não mediu: {r['caso']} ({r['falha']})" for r in registros if r["falha"] is not None]
    print("\n".join(linhas), flush=True)


def main() -> None:
    ferramenta, medida, modelo = (sys.argv[1:] + [""] * 3)[:3]
    if ferramenta not in FERRAMENTAS or medida not in ("", *medidas()):
        sys.exit(__doc__)
    for nome in [medida] if medida else medidas():
        for com_skill in (True, False) if medidas()[nome][1] else (True,):
            medir(ferramenta, modelo or FERRAMENTAS[ferramenta][1], nome, com_skill)


if __name__ == "__main__":
    main()
