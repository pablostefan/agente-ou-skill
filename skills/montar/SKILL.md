---
name: montar
description: Entrevista a pessoa, decide se a ideia pede skill, subagente, regra fixa, hook, MCP ou nada, e monta o arquivo com ela. Use quando alguém quiser criar uma skill ou um agente, perguntar "isso é skill ou agente?" ou reclamar que repete sempre a mesma explicação para a IA.
license: MIT
---

# Montar uma skill ou um agente

Ajude a pessoa a escolher a menor peça que resolve o problema dela e a construir essa peça. A pessoa pode não ser técnica: explique cada termo na primeira vez, em uma frase.

O pedido pode já vir com a resposta embutida ("quero um agente que..."). Trate isso como a ideia dela, e não como a decisão. Se outra peça servir melhor, diga.

## 1. Olhe antes de perguntar

O que dá para descobrir sozinho não vira pergunta. Procure:

- skills e agentes que já existem no projeto e na pasta pessoal (`.claude/skills`, `.claude/agents`, `.agents/skills`), lendo só nome e descrição;
- regras em `CLAUDE.md` ou `AGENTS.md` que já tratem do assunto.

Se algo existente já cobre a ideia, proponha melhorar o que existe.

## 2. Entreviste em rodadas

Faça de 1 a 3 perguntas por rodada, numeradas, cada uma com a resposta que você recomenda e o motivo em poucas palavras. A pessoa pode responder só "sim" para aceitar todas. Pergunte apenas o que já dá para responder agora: o que depende de outra resposta fica para a rodada seguinte.

Comece por um caso real: "me conte a última vez que você precisou disso". Depois cubra, na ordem que fizer sentido, só o que ainda não ficou claro:

| Falta saber | Por que muda a decisão |
|---|---|
| Com que frequência acontece | Uma vez só não precisa de peça nenhuma |
| Se os passos são sempre os mesmos | Receita conhecida pede skill |
| Se a tarefa lê muita coisa e só o resultado interessa | Trabalho volumoso e separado pede subagente |
| Se precisa da conversa atual para funcionar | O subagente não vê a conversa |
| Se pode falhar de vez em quando | O que nunca pode falhar pede hook |
| Se depende de um sistema de fora | Acesso a dados pede MCP ou linha de comando |
| O que ela pode alterar ou enviar | Define as permissões |
| Como saber que o resultado ficou bom | Vira o teste |
| Se é só dela, do time ou do público | Define onde guardar |

Pare quando nenhuma resposta nova mudaria a decisão. Em geral bastam duas ou três rodadas.

## 3. Dê o veredito

Leia [references/decisao.md](references/decisao.md) e responda neste formato:

```
Recomendo: <peça>
Porque: <o fato da entrevista que decidiu>
Por que não <a alternativa mais próxima>: <uma frase>
Custo: <quando ocupa a conversa e quanto trabalho dá manter>
Mudaria de ideia se: <o que faria outra peça vencer>
```

"Nada, é só pedir na conversa" é um veredito válido. Se a ideia tiver partes diferentes, dê uma peça para cada parte, usando o menor número possível.

Espere a pessoa confirmar antes de criar qualquer arquivo.

## 4. Monte

- Skill: siga [references/modelo-skill.md](references/modelo-skill.md).
- Subagente: siga [references/modelo-agente.md](references/modelo-agente.md).
- Regra fixa: escreva uma ou duas linhas no `CLAUDE.md` ou `AGENTS.md` do projeto.
- Hook ou MCP: confira o formato na documentação oficial da ferramenta antes de escrever, porque ele muda. Um hook roda comandos sozinho, então mostre o comando e explique o que ele faz.

Mostre onde o arquivo vai ficar. Nunca sobrescreva um arquivo existente sem mostrar a diferença. Dê só as permissões que a entrevista justificou.

## 5. Teste

1. Escreva três pedidos que devem acionar a peça e dois parecidos que não devem. Confira a descrição contra os cinco e ajuste.
2. Rode com o caso real da entrevista, em uma conversa nova, porque a atual já conhece a resposta.
3. Compare com o critério de "ficou bom" que a pessoa deu. Se falhar, corrija a causa em vez de empilhar regras.

Se não puder rodar algum teste, diga qual ficou faltando.

## 6. Entregue

Diga em poucas linhas o que foi criado e onde, como chamar, o que foi testado e como desfazer. Se a peça usar algo baixado da internet, sugira conferir antes com a skill `conferir`.
