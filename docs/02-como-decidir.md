# 2. Como decidir

A regra geral é usar a menor peça que resolve. Anthropic, OpenAI e Microsoft dizem isso de formas diferentes: comece simples e só acrescente agentes quando o simples não der conta [(1, 5, 7)](fontes.md).

A tabela que a entrevista usa fica em [decisao.md](../skills/montar/references/decisao.md). Aqui está o porquê de cada passo.

## O que faz você precisar de cada uma

| Você percebe que | Peça |
|---|---|
| A IA errou a mesma convenção duas vezes | Regra fixa |
| Você colou a mesma explicação pela terceira vez | Skill |
| Uma tarefa paralela encheu a conversa de coisa que você não vai reler | Subagente |
| Algo precisa acontecer toda vez, sem você pedir | Hook |
| Você copia dados de um sistema que a IA não enxerga | MCP |
| Um segundo projeto precisa do mesmo conjunto | Plugin |

Esses sinais seguem a [documentação do Claude Code](https://code.claude.com/docs/en/features-overview).

## Pedido não é garantia

Uma skill ou uma regra fixa pede. A IA costuma obedecer, mas pode esquecer ou entender errado. Se a falha for inaceitável, como apagar uma pasta de backup, o lugar é um hook que bloqueia o comando antes de ele rodar.

## Quando vale um subagente

Vale se a resposta importa e o caminho até ela não:

- achar a causa de um erro em dezenas de arquivos de log;
- comparar oito concorrentes, um por ajudante, porque um não depende do outro;
- revisar com olhos que não viram a conversa e sem poder alterar nada.

Não vale se ele teria que perguntar coisas no meio, se cada etapa depende da anterior ou se a tarefa é pequena. Cada ajudante gasta seus próprios tokens, então mais gente na cozinha custa mais.

A OpenAI sugere extrair o máximo de um agente só antes de dividir, e dividir quando as instruções ficam cheias de condições ou quando há ferramentas parecidas demais e ele escolhe errado [(5)](fontes.md).

## Quando não criar nada

Se acontece uma vez, peça na conversa. Se a IA já faz bem sem explicação, a skill só ocuparia espaço. Um jeito de descobrir: faça o pedido em uma conversa nova, sem skill nenhuma. Se o resultado já serve, pare aí.

Próximo: [Escrever uma skill](03-escrever-skill.md).
