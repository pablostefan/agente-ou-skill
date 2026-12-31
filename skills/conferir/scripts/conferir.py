#!/usr/bin/env python3
"""Confere uma skill, um agente ou um plugin antes de instalar. Só lê: nada do alvo é executado.

Saída: 0 = nada encontrado, 1 = leia antes, 2 = não instale, 3 = não deu para conferir.
"""

import argparse
import sys
from pathlib import Path

if sys.version_info < (3, 12):
    sys.exit("Precisa do Python 3.12 ou mais novo.")

from origem import Origem, OrigemInvalida, abrir
from regras import ATENCAO, GRAVE, Achado, conferir_pasta, nome_seguro
from verificador import VERSAO, Laudo, verificar

VEREDITOS = {
    0: "NADA ENCONTRADO. Isso não é garantia: leia o texto antes de instalar.",
    1: "LEIA ANTES. Há pontos que só uma leitura resolve.",
    2: "NÃO INSTALE. Há sinal forte de perigo. Se achar que é engano, entenda cada item antes.",
}
MAXIMO_DE_LINHAS = 40


def decidir(achados: list[Achado], laudo: Laudo) -> int:
    if laudo.recomendacao == "DO_NOT_INSTALL" or any(a.nivel == GRAVE for a in achados):
        return 2
    # Só "SAFE" passa: falha, laudo incompleto ou resposta desconhecida nunca viram aprovação.
    limpo = laudo.recomendacao == "SAFE" and laudo.completo and not laudo.itens
    return 0 if limpo and not achados else 1


def relatorio(origem: Origem, achados: list[Achado], laudo: Laudo, codigo: int) -> str:
    # Nunca mostra trecho do alvo: o texto dele poderia dar ordens para a IA que lê este relatório.
    ordem = sorted(achados, key=lambda a: (a.nivel != GRAVE, a.arquivo, a.linha))
    nossos = [f"{a.nivel}: {a.motivo} em {nome_seguro(a.arquivo)}:{a.linha or '-'}" for a in ordem]
    estado = laudo.falha and f"NÃO RODOU: {laudo.falha}"
    estado = estado or f"{laudo.recomendacao}{'' if laudo.completo else ', análise incompleta'}"
    linhas = [
        f"VEREDITO: {VEREDITOS[codigo]}",
        f"Alvo: {origem.descricao}",
        *([f"Cópia para leitura: {origem.caminho}"] if origem.temporaria else []),
        *_dica(origem.caminho),
        "", f"Regras deste projeto ({len(nossos)})", *_lista(nossos),
        "", f"SkillSpector {VERSAO} ({estado})", *_lista(laudo.itens),
    ]
    return "\n".join(map(_limpar, linhas))


def _dica(alvo: Path) -> list[str]:
    skills = sorted(alvo.rglob("SKILL.md"))
    if len(skills) < 2:
        return []
    return [f"Dica: há {len(skills)} skills aqui. Confira só a pasta da que você quer, como "
            f"{nome_seguro(str(skills[0].parent.relative_to(alvo)))}: é mais rápido e dá menos alarme falso."]


def _lista(itens: list[str]) -> list[str]:
    sobra = len(itens) - MAXIMO_DE_LINHAS
    corte = [f"  ... e mais {sobra}"] if sobra > 0 else []
    return [f"  - {item}" for item in itens[:MAXIMO_DE_LINHAS]] + corte or ["  nada"]


def _limpar(linha: str) -> str:
    """Nome de arquivo também vem de fora: tira cor, quebra de linha e caractere invisível."""
    return "".join(c if c.isprintable() else "?" for c in linha)[:300]


def main() -> int:
    leitor = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    leitor.add_argument("alvo", help="pasta, arquivo, dono/repositorio ou link do GitHub")
    try:
        origem = abrir(leitor.parse_args().alvo)
        achados = conferir_pasta(origem.caminho)
    except (OrigemInvalida, OSError) as erro:
        print(_limpar(f"NÃO DEU PARA CONFERIR: {erro}"), file=sys.stderr)
        return 3
    print("Conferindo sem executar nada do alvo. Pode levar alguns minutos.", file=sys.stderr)
    achados += [Achado(ATENCAO, nome, 0, motivo) for nome, motivo in origem.avisos]
    laudo = verificar(Path(origem.caminho))
    codigo = decidir(achados, laudo)
    print(relatorio(origem, achados, laudo, codigo))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
