# Modelo de skill

Uma pasta com um arquivo `SKILL.md`. O nome da pasta é o mesmo do campo `name`.

```markdown
---
name: notas-de-versao
description: Escreve as notas de uma versão a partir dos commits. Use quando pedirem changelog, notas de versão ou "o que mudou".
---

# Notas de versão

1. Liste os commits desde a última tag.
2. Separe em Novidades, Correções e Mudanças que quebram algo.
3. Escreva cada item do ponto de vista de quem usa.

## Exemplo

Entrada: `fix: null pointer no upload`
Saída: O app não fecha mais ao enviar um arquivo.

A saída conta o que a pessoa percebe, e não o que mudou no código.

Pronto quando: todo commit que o usuário percebe aparece uma vez, e nenhum interno aparece.
```

## Onde guardar

| Para quem | Claude Code | Codex |
|---|---|---|
| Só a pessoa, em todos os projetos | `~/.claude/skills/<nome>/` | `~/.agents/skills/<nome>/` |
| Quem usa o projeto | `.claude/skills/<nome>/` | `.agents/skills/<nome>/` |

## O que confere uma boa skill

- [ ] `name` com letras minúsculas, números e hífen, até 64 caracteres.
- [ ] `description` diz o que faz e quando usar, com as palavras que a pessoa usaria. É só isso que a IA vê antes de decidir abrir a skill.
- [ ] O texto traz o que a IA não teria como saber. Conhecimento geral fica de fora.
- [ ] Explica o motivo das regras importantes, para a IA acertar também no caso que você não previu.
- [ ] Se o formato ou o tom importa, traz exemplos de entrada e saída aprovados pela pessoa, com a regra que eles mostram.
- [ ] Diz como saber que terminou.
- [ ] Menos de 500 linhas. Detalhe que só às vezes é usado vai para `references/`, com um link que diz quando abrir.
- [ ] Trabalho exato e repetido, como converter ou validar, vira arquivo em `scripts/`.
- [ ] Nenhuma senha, chave, dado pessoal (inclusive nos exemplos) ou caminho que só existe no seu computador.
- [ ] Se faz algo sem volta, como publicar ou apagar, pede confirmação. No Claude Code, `disable-model-invocation: true` deixa a skill ser chamada só pela pessoa.
