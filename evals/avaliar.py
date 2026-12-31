#!/usr/bin/env python3
"""Mede a skill `montar`. Gasta tokens: são 36 chamadas curtas.

Uso: python3 evals/avaliar.py [modelo]
Tudo roda com e sem a skill, para mostrar o que ela de fato acrescenta:
- decisão: com a história completa, recomenda a peça certa?
- abertura: com uma ideia vaga, entrevista antes de escrever o arquivo?
"""

import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PECAS = ["skill", "subagente", "regra fixa", "hook", "mcp", "nada"]
PEDIDO = (
    "A entrevista acabou e a pessoa não tem mais nada a acrescentar. Diga qual é a peça principal "
    f"para a ideia dela. Termine com uma linha só com uma destas palavras: {', '.join(PECAS)}.\n\nIdeia: "
)


IDEIAS_VAGAS = [
    "Quero um agente para notas de versão.",
    "Cria uma skill de atendimento ao cliente para mim.",
    "Quero um agente que cuide dos meus testes.",
    "Preciso de uma skill para relatório.",
    "Faz um agente que revisa contrato.",
    "Quero automatizar meus posts com um agente.",
]


def perguntar(mensagem: str, instrucoes: str, modelo: str) -> tuple[str, float]:
    comando = ["claude", "-p", "--model", modelo, "--tools", "", "--setting-sources", "",
               "--strict-mcp-config", "--no-session-persistence", "--output-format", "json",
               "--system-prompt", "Você ajuda pessoas a configurar o Claude Code.\n\n" + instrucoes]
    with tempfile.TemporaryDirectory() as vazia:
        fim = subprocess.run(comando, input=mensagem, cwd=vazia, capture_output=True,
                             text=True, timeout=180, check=True)
    dados = json.loads(fim.stdout)
    return dados["result"].strip(), dados["total_cost_usd"]


def acertou(resposta: str, peca: str) -> bool:
    return resposta.splitlines()[-1].strip(" *.`").lower() == peca


def entrevistou(resposta: str) -> bool:
    return 1 <= resposta.count("?") <= 6 and "name:" not in resposta


def main() -> None:
    modelo = sys.argv[1] if len(sys.argv) > 1 else "haiku"
    casos = json.loads((RAIZ / "evals/casos.json").read_text(encoding="utf-8"))
    pasta = RAIZ / "skills/montar"
    skill = "\n\n".join((pasta / nome).read_text(encoding="utf-8")
                        for nome in ("SKILL.md", "references/decisao.md"))
    mensagens = [PEDIDO + caso["ideia"] for caso in casos] + IDEIAS_VAGAS
    for nome, instrucoes in (("com a skill", skill), ("sem a skill", "")):
        with ThreadPoolExecutor(6) as fila:
            saidas = list(fila.map(lambda m: perguntar(m, instrucoes, modelo), mensagens))
        respostas = [resposta for resposta, _ in saidas]
        decisoes = [acertou(r, c["peca"]) for r, c in zip(respostas, casos)]
        aberturas = [entrevistou(r) for r in respostas[len(casos):]]
        print(f"{nome}: decisão {sum(decisoes)}/{len(decisoes)}, abertura {sum(aberturas)}/{len(aberturas)}, "
              f"US$ {sum(custo for _, custo in saidas):.3f}")
        for caso in (c for c, ok in zip(casos, decisoes) if not ok):
            print(f"  errou: {caso['ideia'][:70]}")


if __name__ == "__main__":
    main()
