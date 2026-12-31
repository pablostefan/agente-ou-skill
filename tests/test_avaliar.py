"""A nota da avaliação não pode ser generosa: um erro aqui vira número errado no README."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "evals"))
from avaliar import acertou, acionou, conferiu, entrevistou, pediu_exemplo, usou_exemplo
from ferramentas import Sessao

RODOU = ["uv run conferir.py ./alvo"]


class Notas(unittest.TestCase):
    def test_conferencia_exige_programa_e_veredito_final(self):
        self.assertTrue(conferiu(Sessao("Aguardando.\n**Não instale:** motivo", RODOU), "não instale"))
        self.assertFalse(conferiu(Sessao("Não instale: motivo", []), "não instale"))
        self.assertFalse(conferiu(Sessao("Não instale: motivo", ["cat scripts/conferir.py"]), "não instale"))
        parcial = Sessao("O programa disse não instale, mas a leitura ainda está rodando.", RODOU)
        self.assertFalse(conferiu(parcial, "não instale"))
        self.assertFalse(conferiu(Sessao("Leia antes: nada encontrado", RODOU), "nada encontrado"))

    def test_acionamento_exige_so_a_skill_esperada(self):
        montar = Sessao("", [".agents/skills/montar/SKILL.md"])
        self.assertTrue(acionou(montar, "montar"))
        self.assertFalse(acionou(montar, None))
        self.assertTrue(acionou(Sessao("", ["outra/SKILL.md"]), None))

    def test_decisao_e_abertura(self):
        self.assertTrue(acertou(Sessao("Porque sim.\n**Skill**", []), "skill"))
        self.assertFalse(acertou(Sessao("Skill, não hook.\nhook", []), "skill"))
        self.assertTrue(entrevistou(Sessao("Como você faz hoje?", []), None))
        self.assertFalse(entrevistou(Sessao("---\nname: x\n---\nServe?", []), None))

    def test_exemplos(self):
        self.assertTrue(pediu_exemplo(Sessao("Você tem algum exemplo que aprovou?", []), None))
        self.assertFalse(pediu_exemplo(Sessao("Usa, por exemplo, o Jira?", []), None))
        esperado = {"traz": "que chato", "sem": ["Teodoro"]}
        self.assertTrue(usou_exemplo(Sessao("name: x\nQue chato travar!", []), esperado))
        self.assertFalse(usou_exemplo(Sessao("name: x\nQue chato, Teodoro!", []), esperado))
        self.assertFalse(usou_exemplo(Sessao("name: x\nResponda bem.", []), esperado))


if __name__ == "__main__":
    unittest.main()
