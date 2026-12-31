---
name: notas-de-versao
description: Escreve o rascunho das notas de versão do app para quem o usa, a partir dos commits. Use quando pedirem notas de versão, changelog, texto de atualização da loja ou "o que mudou nesta versão".
---

# Notas de versão

1. Ache o ponto de partida: a última tag (`git describe --tags --abbrev=0`). Se a pessoa indicar outra versão ou intervalo, use o dela. Se o commit atual já tiver a tag da versão nova, compare com a tag anterior. Sem nenhuma tag, pergunte desde quando.
2. Liste os commits do intervalo com o corpo da mensagem (`git log <tag>..HEAD --format='%h %s%n%b'`). Quando a mensagem não disser o que muda para o usuário, leia o diff do commit.
3. Fique só com o que quem usa o app percebe. Lint, testes, refatoração e configuração ficam de fora. Mudança desfeita dentro do mesmo intervalo também.
4. Agrupe e omita o grupo vazio:
   - **Atenção**: algo que deixou de existir ou que a pessoa precisa fazer diferente (commits com `!` ou `BREAKING CHANGE`). Vem primeiro, porque é o que mais afeta quem atualiza.
   - **Novidades**
   - **Correções**
5. Escreva em português simples, uma frase por item, do ponto de vista de quem usa, sem hash, nome de arquivo ou termo técnico. Exemplo: `fix: null pointer no upload` vira "O app não fecha mais ao enviar um arquivo".
6. Não invente benefício, motivo ou alternativa que não esteja nos commits ou no código. Se um item de **Atenção** não disser o que a pessoa deve fazer, pergunte fora do rascunho.

Entregue só o rascunho na conversa, para a pessoa revisar. Não publique, não crie tag e não altere arquivos sem pedido. Depois do rascunho, diga em uma linha o intervalo usado e o que ficou de fora.

Pronto quando: toda mudança que o usuário percebe aparece uma vez, e nenhuma interna aparece.
