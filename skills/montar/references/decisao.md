# Qual peça usar

Percorra na ordem e pare na primeira que servir.

1. **Acontece uma vez, ou a IA já faz bem só pedindo?** Nada. Peça na conversa.
2. **Tem que acontecer toda vez, sem depender de a IA lembrar?** Hook. É um comando que a ferramenta dispara sozinha em um momento certo. Texto em skill ou em `CLAUDE.md` é pedido, e pedido pode falhar.
3. **O que falta é acesso a um sistema de fora?** MCP, ou a linha de comando desse sistema se ela já existir. Se também faltar explicar como usar, some uma skill.
4. **É um fato curto que vale em toda conversa do projeto?** Regra fixa em `CLAUDE.md` ou `AGENTS.md`.
5. **É um trabalho separado, que lê ou gera muita coisa e devolve só um resumo, ou precisa de uma trava de permissão?** Subagente.
6. **É um procedimento que se repete?** Skill.
7. **Outros projetos ou pessoas precisam do mesmo conjunto?** Plugin. É a embalagem das peças acima, e não uma decisão diferente.

## Skill ou subagente

| Pergunta | Skill | Subagente |
|---|---|---|
| O que é | Instruções que a IA lê na hora certa | Outra IA, com conversa própria |
| Vê a conversa atual | Sim | Não, só o recado que recebe |
| Dá para acompanhar e corrigir no meio | Sim | Pouco, você recebe o resultado |
| Enche a conversa | Com o texto dela e tudo o que ler | Só com o resumo final |
| Limita ferramentas de verdade | Não conte com isso | Sim, pela lista `tools` |
| Custo | Baixo | Maior, começa do zero a cada chamada |

Na dúvida entre as duas, comece pela skill. É mais barata, mais fácil de ver funcionando e pode ser usada depois por um subagente.

Sinais de que é subagente:

- a parte importante cabe em um resumo, e o caminho até ela não interessa;
- convém um olhar que não viu a conversa, como em uma revisão;
- precisa de uma trava de permissão, como "pode ler e não pode alterar";
- há várias partes que não dependem uma da outra.

Sinais de que não é subagente, mesmo que a pessoa peça "um agente":

- os passos são sempre os mesmos;
- ele precisaria perguntar coisas no meio do caminho;
- cada etapa depende do que foi conversado antes.

## Combinações comuns

- **Skill e subagente:** a skill guarda a receita, e o subagente a executa em uma conversa separada.
- **Skill e MCP:** o MCP dá o acesso, e a skill ensina como a equipe usa aquele sistema.
- **Regra fixa e skill:** a regra curta fica sempre visível, e o detalhe só entra quando precisa.

Combine apenas quando uma peça sozinha não resolver.

## Casos resolvidos

| Pedido | Peça | O que decidiu |
|---|---|---|
| "Toda semana explico como escrever as notas da versão" | Skill | Mesmo procedimento, repetido |
| "Procurar em milhares de linhas de log a causa do erro" | Subagente | Leitura enorme, resposta curta |
| "Formatar o código sempre que um arquivo for salvo" | Hook | Não pode depender de lembrar |
| "Aqui usamos pnpm, e ele insiste no npm" | Regra fixa | Fato curto, vale sempre |
| "Consultar os pedidos no nosso banco" | MCP | Falta acesso |
| "Traduzir este e-mail" | Nada | Acontece uma vez |
| "Um agente que faz o checklist de publicação comigo" | Skill | Passos fixos e conversa no meio |
| "Revisar meu código sem poder mexer nele" | Subagente | Olhar novo e trava de permissão |
