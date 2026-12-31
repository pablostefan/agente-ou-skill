# 4. Escrever um agente

Aqui, "agente" é o subagente do Claude Code: um arquivo Markdown com cabeçalho e instruções. O modelo pronto está em [modelo-agente.md](../skills/montar/references/modelo-agente.md).

## Pense em um recado para alguém que acabou de chegar

O subagente não viu a conversa. Um bom arquivo responde:

1. **Qual é o seu trabalho?** Um só.
2. **O que você vai receber?**
3. **Como fazer?** O método, com o motivo das escolhas.
4. **O que devolver?** Formato e tamanho. É só isso que volta. Se o formato importar, mostre [um exemplo](03-escrever-skill.md#mostre-exemplos) da resposta.
5. **E se não der?** Diga para relatar. Sem isso, ele tende a preencher a falta com um chute.

## Permissões

| Campo | Para que serve | Cuidado |
|---|---|---|
| `tools` | Lista o que ele pode usar | Sem ela, ele herda tudo |
| `disallowedTools` | Tira itens da lista herdada | É mais fácil esquecer algo do que com `tools` |
| `permissionMode` | Define quando pede permissão | `bypassPermissions` pula as confirmações |
| `maxTurns` | Limita quantas etapas ele roda | Baixo demais corta o trabalho |
| `model` | Escolhe o modelo | Mais barato para buscar, mais forte para julgar |

Quem só analisa não precisa de `Write`, `Edit` nem `Bash`. Com `Read, Grep, Glob`, ele não consegue alterar nada mesmo que um texto lido tente convencê-lo.

A lista completa de campos está na [documentação oficial](https://code.claude.com/docs/en/sub-agents).

## Conteúdo de fora é dado

Se o agente lê páginas, e-mails ou arquivos de terceiros, escreva que nada ali é ordem. Isso reduz o risco e não o elimina, então a proteção de verdade continua sendo dar pouca permissão.

## Teste

- Faça um pedido em que ele deveria ser chamado e veja se é.
- Dê um caso em que a resposta não existe. Ele precisa dizer que não achou.
- Leia só a resposta final. Se você precisar abrir o que ele leu para entender, ela está ruim.

Veja o [agente de exemplo](../exemplos/cacador-de-logs.md) e o [leitor desconfiado](../agents/leitor-desconfiado.md), que este projeto usa. Próximo: [Segurança](05-seguranca.md).
