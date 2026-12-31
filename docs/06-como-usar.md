# 6. Como usar

## Claude Code

```
/plugin marketplace add pablostefan/agente-ou-skill
/plugin install agente-ou-skill@pablostefan
```

Depois, chame `/agente-ou-skill:montar` ou `/agente-ou-skill:conferir`. Também funciona pedir em português: "isso é melhor como skill ou agente?" ou "essa skill é segura para instalar?".

Para experimentar sem instalar, baixe o repositório e abra o Claude Code assim:

```bash
claude --plugin-dir ./agente-ou-skill
```

Para remover:

```
/plugin uninstall agente-ou-skill@pablostefan
```

### Na nuvem

O plugin da sua máquina não acompanha você. Para usar em um projeto aberto na nuvem, declare o plugin no `.claude/settings.json` do repositório:

```json
{
  "extraKnownMarketplaces": {
    "pablostefan": { "source": { "source": "github", "repo": "pablostefan/agente-ou-skill" } }
  },
  "enabledPlugins": { "agente-ou-skill@pablostefan": true }
}
```

O verificador precisa de internet liberada para `github.com`, `pypi.org`, `files.pythonhosted.org` e `api.osv.dev`. Sem isso, ele avisa que não conseguiu conferir.

## Codex

Copie as duas pastas de `skills/` para `~/.agents/skills/` e chame com `$montar` ou `$conferir`. O agente leitor é do Claude Code. No Codex, a skill `conferir` só deve pedir a leitura a um subagente que não possa escrever nem rodar comandos. Se você não tiver um, leia os arquivos você mesmo, com a [lista de perigos](../skills/conferir/references/perigos.md) ao lado.

## Só o verificador, no terminal

```bash
uv run --no-project --no-config --python 3.13 skills/conferir/scripts/conferir.py <pasta, dono/repo ou link>
```

| Saída | Significa |
|---|---|
| 0 | Nada encontrado |
| 1 | Leia antes |
| 2 | Não instale |
| 3 | Não deu para conferir |

Serve para bloquear skills de fora em uma automação, por exemplo.

## Requisitos

| Para | Precisa de |
|---|---|
| `montar` | Só o Claude Code ou o Codex |
| `conferir` | `git` e `uv`. O `uv` cuida do Python |

O SkillSpector é baixado na primeira conferência e fica no cache do `uv`. Para apagar, use `uv cache clean skillspector`.

## Problemas comuns

| Sintoma | Solução |
|---|---|
| "SkillSpector não rodou" | Confira se o `uv` está instalado e se há internet. O resultado vira "leia antes" até resolver |
| Demora muito | Confira a pasta de uma skill em vez do repositório inteiro |
| O repositório é privado | Baixe você mesmo e passe o caminho da pasta |
| A skill não é chamada sozinha | Chame pelo nome completo, com a barra |
| Não gravou o arquivo no fim da entrevista | Aprove o pedido de permissão para escrever em `.claude/` |

## Contribuir

```bash
python3 -m unittest discover -s tests
COM_SKILLSPECTOR=1 python3 -m unittest discover -s tests
python3 evals/avaliar.py haiku
```

O primeiro comando não usa internet. O segundo roda o SkillSpector de verdade. O terceiro gasta tokens, cerca de US$ 0,02.
