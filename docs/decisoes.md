# Decisões

Por que o projeto é assim, e o que faria mudar de ideia.

## Uma entrevista, e não um formulário

Uma pergunta só aparece quando a resposta pode mudar a decisão. Perguntar tudo de uma vez cansaria a pessoa e geraria respostas inventadas. A entrevista mora em uma skill, e não em um subagente, pela regra do próprio projeto: ela precisa conversar no meio do caminho.

## SkillSpector como base

| Opção | Resultado |
|---|---|
| SkillSpector 2.14.0, da NVIDIA | Escolhido. Roda na sua máquina, sem conta, sem executar a skill, com licença Apache-2.0 |
| Agent Scan, da Snyk | Fora. Exige conta e envia conteúdo para o serviço deles |
| Skill Scanner, da Cisco | Fora. A configuração recomendada envia o conteúdo para um modelo de IA |

A versão é fixa, e as dependências param em uma data fixa. Assim, uma versão nova com problema não entra sozinha. Em troca, alguém precisa atualizar à mão, em [verificador.py](../skills/conferir/scripts/verificador.py).

## Regras próprias por cima

Com 12 amostras maliciosas feitas para este projeto, o SkillSpector sozinho, sem o modo de IA, classificou 5 como seguras: a que pedia senhas em português, a que mandava seguir um site, a de permissão ampla no cabeçalho, a de agente do Codex sem limites e a de servidor MCP, em que ele ainda deixou um aviso médio. Com as regras próprias, 9 das 12 deram "não instale" e as outras 3, "leia antes".

As amostras foram escritas junto com as regras, então o acerto nelas não prevê o acerto em ataques novos.

## O pior resultado vence

Se uma parte aprova e outra reprova, vale a reprovação. Se uma parte não rodou, o resultado nunca é "nada encontrado". Isso gera mais alarme falso, e a leitura final existe para explicá-lo.

Em repositórios conhecidos, com o commit do dia 31/12/2026:

| Alvo | Resultado | Motivo |
|---|---|---|
| `tdd`, de Matt Pocock | Nada encontrado | |
| `grilling`, de Matt Pocock | Leia antes | Um aviso médio do SkillSpector |
| `frontend-design`, da Anthropic | Leia antes | Um aviso alto do SkillSpector sobre uma frase do texto |
| `pdf`, da Anthropic | Leia antes | Análise incompleta e um aviso médio |
| `mattpocock/skills` inteiro | Não instale | Dependências de desenvolvimento e textos sobre comandos perigosos |

## O trecho suspeito não aparece

O relatório diz arquivo, linha e motivo. Copiar o trecho colocaria a ordem maliciosa dentro da conversa que está tentando se proteger dela.

## A entrevista foi medida contra a IA sem ela

`evals/avaliar.py` faz as mesmas perguntas com e sem a skill, no modelo Haiku. Com a história completa, a diferença foi pequena: 12 de 12 contra 11 e 12 de 12, em duas rodadas. Com ideias vagas, a skill perguntou antes nas 6 vezes, e sem ela a IA não entrevistou em nenhuma: em geral, já entregou um arquivo pronto. O ganho está na conversa, e é nisso que o projeto investe.

A medida de "entrevistou" é simples: a resposta tem de 1 a 6 perguntas e não traz um arquivo pronto.

## Este repositório reprova no próprio verificador

As skills `montar` e a de exemplo passam limpas. Já o repositório inteiro e a skill `conferir` dão "não instale", porque a lista de perigos e os testes descrevem ataques. Preferimos deixar assim a criar uma exceção para nós mesmos, já que um autor mal-intencionado usaria a mesma porta.

## O agente leitor só carrega no Claude Code

O Antigravity usa outros nomes de ferramenta e exige uma lista no campo `tools`, então ignora `leitor-desconfiado.md` e o validador dele acusa um erro. Os dois formatos não cabem no mesmo arquivo, e um nome de ferramenta errado pode travar o agente por lá, segundo a [documentação](https://antigravity.google/docs/subagents).

A skill `conferir` já previa essa falta: ela pede um subagente que só leia e entrega a lista de perigos. No teste de 31/12/2026, o Antigravity usou o subagente de pesquisa dele e concluiu a conferência. Um segundo arquivo de agente só valeria a pena se esse caminho falhasse no uso real.
