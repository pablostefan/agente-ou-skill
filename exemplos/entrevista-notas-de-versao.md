# Uma entrevista de verdade

Conversa gravada em 31/12/2026, em um projeto de teste com cinco commits. O texto da IA está como ela escreveu. Só a última resposta foi resumida.

## A pessoa pede

> /agente-ou-skill:montar Quero um agente para escrever as notas de versão do meu app

## A entrevista responde

> Antes de criar, quero confirmar se um agente é mesmo a melhor peça. Um **agente** (ou subagente) é outra IA, com uma conversa própria, que não vê a sua e devolve só o resultado. Uma **skill** é uma receita escrita que a IA lê na hora certa, na própria conversa.
>
> Procurei nas suas skills e agentes e não vi, pelos nomes, nada feito para notas de versão. Nesta pasta só há um `README.md` de teste, então também não vi o código do app.
>
> 1. **Conte a última vez que você escreveu essas notas: de onde tirou o que mudou, e o que entregou no fim?**
>    Meu palpite é que as mudanças vieram dos commits (o histórico de alterações salvas no código) e viraram uma lista curta para o usuário do app. Se veio da memória, de tarefas em um quadro ou de outro lugar, me diga. Se tiver o texto que ficou pronto, cole aqui: ele serve de modelo.
>
> 2. **Com que frequência isso acontece, e os passos são sempre os mesmos?**
>    Meu palpite é a cada versão publicada, sempre assim: juntar as mudanças, separar o que o usuário percebe e escrever. Se for isso, recomendo uma **skill** em vez de um agente, porque é uma receita repetida e você pode corrigir o texto no meio do caminho.
>
> 3. **Para quem é o texto, e o que faria você dizer "ficou bom"?**
>    Recomendo escrever para quem usa o app, em linguagem simples, sem termos técnicos, só com o que a pessoa percebe. A IA entregaria apenas o rascunho, sem publicar nada, para você revisar antes.
>
> Se os três palpites estiverem certos, basta responder "sim". Nesse caso, me diga só onde fica o código do app.

## A pessoa responde

> Sim para as três. O código é esta pasta mesmo. Pode criar no projeto.

## O resultado

A IA escreveu [esta skill](notas-de-versao/SKILL.md), sem mudar mais nada. O teste rodou sem ninguém para aprovar permissões, então ela não conseguiu gravar o arquivo. Ela avisou que não tinha gravado, mostrou o conteúdo e explicou como criar.

Repare que o pedido era "um agente", e a pergunta 2 já explica por que uma receita serve melhor: os passos se repetem e a pessoa quer corrigir o texto no meio do caminho.
