# 1. Conceitos

## Agente

Um chat comum responde. Um agente trabalha: usa ferramentas, olha o resultado e escolhe o próximo passo até terminar. O Claude Code e o Codex já são agentes. Você não precisa criar um para começar.

A Anthropic separa duas coisas que costumam se misturar. Em um **fluxo**, o caminho está definido de antemão. Em um **agente**, o modelo escolhe o caminho. A recomendação dela é começar pelo mais simples e só aumentar quando houver ganho [(1)](fontes.md).

## Skill

Uma pasta com um arquivo `SKILL.md`: a receita. A IA vê apenas o nome e a descrição de cada skill. Quando um pedido combina com a descrição, ela abre o texto inteiro. Arquivos de apoio só são lidos se a receita mandar.

Por isso dá para ter várias skills sem encher a conversa. E por isso a descrição é a parte mais importante: se ela for ruim, a receita nunca sai da gaveta.

O formato é [aberto](https://agentskills.io/specification) e funciona em várias ferramentas.

## Subagente

Outra IA, com conversa própria. Ela recebe um recado, trabalha separado e devolve uma resposta. É o que a maioria das pessoas quer dizer com "criar um agente".

Serve para não encher a conversa principal, para ter um olhar que não viu o que foi conversado e para limitar permissões. Em troca, começa do zero a cada chamada e não sabe nada além do recado.

## As outras peças

| Peça | O que é | Na cozinha |
|---|---|---|
| Regra fixa (`CLAUDE.md`, `AGENTS.md`) | Texto lido em toda conversa do projeto | O aviso na parede |
| Hook | Comando que a ferramenta dispara sozinha em um momento certo | O alarme do forno |
| MCP | Conexão com um sistema de fora, como banco de dados ou agenda | A porta para o fornecedor |
| Plugin | Pacote que junta as peças acima para instalar de uma vez | A caixa com o kit completo |

## O espaço da conversa

A IA tem um limite do que consegue manter em vista ao mesmo tempo, chamado de contexto. Quanto mais coisa irrelevante ali, mais caro e pior fica o trabalho. Quase toda decisão deste guia existe para cuidar desse espaço:

| Peça | Quando ocupa a conversa |
|---|---|
| Regra fixa | Sempre |
| Skill | Só a descrição, até ser usada |
| Subagente | A descrição, e depois o resumo que ele devolve |
| Hook | Nada, a não ser que devolva um texto |

Próximo: [Como decidir](02-como-decidir.md).
