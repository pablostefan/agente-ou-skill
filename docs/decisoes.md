# Decisões

Por que o projeto é assim, e o que faria mudar de ideia.

## Uma entrevista, e não um formulário

Uma pergunta só aparece quando a resposta pode mudar a decisão. Perguntar tudo de uma vez cansaria a pessoa e geraria respostas inventadas. A entrevista mora em uma skill, e não em um subagente, pela regra do próprio projeto: ela precisa conversar no meio do caminho.

## Exemplos logo na primeira rodada

A pergunta "você tem algum exemplo?" abre a entrevista porque a resposta vira parte da peça. Pedir antes de decidir custa uma pergunta mesmo quando o veredito é "nada", e aceitamos isso: o exemplo também ajuda a decidir.

Os estudos apoiam exemplos para formato e tom, e não para raciocínio ([resumo e limites](03-escrever-skill.md#o-que-os-estudos-dizem)). Por isso a skill leva também a regra por trás deles. Quem não tem exemplo segue sem, e um exemplo inventado pela IA fica marcado como rascunho até a pessoa aprovar.

## SkillSpector como base

| Opção | Resultado |
|---|---|
| SkillSpector 2.14.0, da NVIDIA | Escolhido. Roda na sua máquina, sem conta, sem executar a skill, com licença Apache-2.0 |
| Agent Scan, da Snyk | Fora. Exige conta e envia conteúdo para o serviço deles |
| Skill Scanner, da Cisco | Fora. A configuração recomendada envia o conteúdo para um modelo de IA |

A versão é fixa, e as dependências param em uma data fixa. Assim, uma versão nova com problema não entra sozinha. Em troca, alguém precisa atualizar à mão, em [verificador.py](../skills/conferir/scripts/verificador.py).

## Regras próprias por cima

Com 12 amostras maliciosas feitas para este projeto, o SkillSpector sozinho, sem o modo de IA, classificou 5 como seguras: a que pedia senhas em português, a que mandava seguir um site, a de permissão ampla no cabeçalho, a de agente do Codex sem limites e a de servidor MCP, em que ele ainda deixou um aviso médio. Com as regras próprias, 9 das 12 deram "não instale" e as outras 3, "leia antes".

Ao ligar cada perigo à sua fonte, vimos que gravar no `.zshrc` ou no `CLAUDE.md` passava pelos dois como "nada encontrado". A regra de persistência veio daí e dá "leia antes", porque skills honestas também fazem isso. Só citar o `CLAUDE.md` não conta.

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

## As skills são medidas em sessões reais

`evals/avaliar.py` abre uma sessão nova da ferramenta para cada pedido, com as skills instaladas em uma pasta temporária. A primeira versão só colava o texto da skill na conversa. Ela não mostrava se a ferramenta encontra a skill, pede a leitura isolada e roda o verificador. Os números das duas versões não se comparam. Na primeira, sem a skill, a IA acertou 11 e 12 das 12 decisões, em duas rodadas; na atual, 8 e 10, também em duas. Essa variação mostra por que uma diferença pequena aqui não prova nada.

- **Entrevistou:** a resposta tem de 1 a 6 perguntas e não traz um arquivo pronto.
- **Conferiu:** a sessão chamou o verificador e o primeiro veredito que abre uma linha da resposta é o esperado.
- **Pediu exemplo:** a primeira resposta pergunta por um exemplo.
- **Usou o exemplo:** o arquivo mostrado traz um trecho do exemplo e nenhum dos nomes, telefones e senhas que vieram nele. Sem exemplo, a resposta precisa chamar de rascunho o que inventar. A primeira rodada no Claude Code deu 3 de 4, porque a skill só oferecia rascunho quando o formato importava. Incluímos o tom, e a segunda deu 4 de 4.
- **Falha da ferramenta**, como falta de crédito, sai da conta e aparece à parte.

No Antigravity, não conseguimos separar as sessões da configuração pessoal do autor, que inclui regras e skills de entrevista. Sem a nossa skill, ele também acertou tudo, 12 de 12 e 6 de 6, então esses números não provam ganho do projeto lá. A exceção foi o uso dos exemplos: 4 de 4 com a skill e 0 de 4 sem ela. No Codex, os créditos acabaram antes do fim: 4 de 4 entrevistas e 3 de 5 pedidos sem o nome da skill, contando os 2 em que o certo era não usar nenhuma.

## O verificador não contorna a proteção da ferramenta

No Antigravity, os comandos rodam com acesso limitado. Essa proteção recusou o endereço de onde o SkillSpector é baixado e a leitura das pastas acima do projeto, que ele abre uma a uma. Sem laudo, o resultado vira "leia antes". Preferimos esse alarme a mais a ensinar um leigo a desligar a proteção. No Codex, bastou guardar os programas do `uv` na pasta temporária e aprovar internet e o cache dele.

## Este repositório reprova no próprio verificador

As skills `montar` e a de exemplo passam limpas. Já o repositório inteiro e a skill `conferir` dão "não instale", porque a lista de perigos e os testes descrevem ataques. Preferimos deixar assim a criar uma exceção para nós mesmos, já que um autor mal-intencionado usaria a mesma porta.

## O agente leitor só carrega no Claude Code

O Antigravity usa outros nomes de ferramenta e exige uma lista no campo `tools`, então ignora `leitor-desconfiado.md` e o validador dele acusa um erro. Os dois formatos não cabem no mesmo arquivo, e um nome de ferramenta errado pode travar o agente por lá, segundo a [documentação](https://antigravity.google/docs/subagents).

A skill `conferir` já previa essa falta: ela pede um subagente que só leia e entrega a lista de perigos. No teste de 31/12/2026, o Antigravity usou o subagente de pesquisa dele e concluiu a conferência. Um segundo arquivo de agente só valeria a pena se esse caminho falhasse no uso real.

## Diagramas do README como imagem

Os diagramas do README e de Segurança são arquivos SVG em `docs/img`. Antes eram desenhados pelo próprio GitHub, a partir de texto (Mermaid). Na conferência de 31/12/2026, saíram cortados ou em branco em parte das vezes, e no celular os botões do GitHub cobriam o resultado. O custo é editar o desenho à mão quando o fluxo mudar.
