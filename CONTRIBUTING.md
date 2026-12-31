# Como contribuir

Correção de texto, alarme falso e ideia nova são bem-vindos. Para algo grande, abra uma issue antes, para combinarmos o caminho.

## Preparar

Você precisa do `git` e do Python 3.12 ou mais novo. Não há nada para instalar.

```bash
git clone https://github.com/pablostefan/agente-ou-skill
cd agente-ou-skill
python3 -m unittest discover -s tests
```

## Fazer a mudança

1. Crie uma branch a partir da `main`. Ela só recebe mudanças por pull request.
2. Leia o [AGENTS.md](AGENTS.md). As regras valem para pessoas e para IAs.
3. Rode os testes e abra o pull request.

| Se você mudar | Faça também |
|---|---|
| Uma regra do verificador | Uma amostra que falha sem a regra e um texto inocente que continua passando, em `tests/` |
| A versão do SkillSpector | `COM_SKILLSPECTOR=1 python3 -m unittest discover -s tests`, que usa internet |
| O texto de uma skill | `python3 evals/avaliar.py claude` (ou `codex`, ou `antigravity`), com o resultado no pull request. São 50 conversas curtas, que gastam a sua cota e podem rodar `uv run` no seu computador: leia antes as skills e amostras que mudaram |
| Uma recomendação nos guias | A origem em [fontes](docs/fontes.md) |
| Uma escolha do projeto | O motivo em [decisões](docs/decisoes.md) |
| A versão do plugin | O mesmo número nos dois `plugin.json` e uma entrada no [histórico](CHANGELOG.md) |

Achou uma falha de segurança? Siga o [SECURITY.md](SECURITY.md) em vez de abrir uma issue.
