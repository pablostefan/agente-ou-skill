# 3. Escrever uma skill

O modelo pronto e a lista de conferência estão em [modelo-skill.md](../skills/montar/references/modelo-skill.md). Este texto explica as escolhas.

## Comece pelo caso real

Pegue a última vez em que você explicou a tarefa e o resultado que aprovou. Os dois juntos já são quase a skill inteira. A Anthropic recomenda testar o pedido sem a skill primeiro e escrever apenas o que faltou [(3)](fontes.md).

## A descrição decide se ela será usada

| Fraca | Boa |
|---|---|
| "Ajuda com documentos" | "Escreve as notas de uma versão a partir dos commits. Use quando pedirem changelog, notas de versão ou 'o que mudou'." |

A boa diz o que faz, quando usar e repete as palavras que a pessoa falaria. Depois de escrever, teste com três pedidos que devem chamar a skill e dois parecidos que não devem.

## O texto

- **Escreva o que a IA não sabe.** O jeito da sua equipe, o erro que sempre acontece, o formato final. Ela já sabe o que é um changelog.
- **Explique o motivo.** "Mudanças que quebram vêm primeiro, porque afetam quem atualiza" ajuda mais do que "SEMPRE coloque primeiro".
- **Ajuste a liberdade ao risco.** Texto criativo aceita orientação geral. Um comando que mexe em banco de dados pede o passo exato.
- **Diga quando acabou.** Um critério que dê para conferir evita entrega pela metade.
- **Mostre um exemplo** de entrada e saída, se o formato importar.

## Divida quando crescer

Mantenha o `SKILL.md` com menos de 500 linhas. O que só se usa às vezes vai para `references/`, com um link que diga quando abrir. O que precisa sair igual toda vez vira um programa em `scripts/`: ele roda, e só o resultado entra na conversa.

```
minha-skill/
  SKILL.md
  references/casos-raros.md
  scripts/validar.py
```

## Teste em conversa nova

A conversa em que você escreveu a skill já conhece a resposta, então não prova nada. Abra outra, faça o pedido como faria no dia a dia e compare com o resultado que você tinha aprovado.

Veja a [skill de exemplo](../exemplos/notas-de-versao/SKILL.md). Próximo: [Escrever um agente](04-escrever-agente.md).
