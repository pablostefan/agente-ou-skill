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

## Mostre exemplos

"Escreva de um jeito simples" cada um entende de um modo. Um par de entrada e saída mostra o tom, o formato e o nível de detalhe de uma vez. Por isso a entrevista pergunta logo no começo: "você tem algum exemplo?".

- **Use exemplos seus, já aprovados.** Entre um e cinco, diferentes entre si. A Anthropic sugere de três a cinco nos pedidos em geral [(14)](fontes.md).
- **Escreva a regra junto.** Sem ela, a IA pode copiar um detalhe que era só daquele caso.
- **Guarde um para o teste.** Acertar o exemplo que está dentro da skill não prova nada.
- **Tire nomes, senhas e dados de clientes.** A skill pode ser compartilhada.
- **Não tem exemplo?** Peça um rascunho à IA, corrija e use a versão corrigida.

### O que os estudos dizem

| Estudo | O que encontrou | Limite |
|---|---|---|
| Brown e outros, 2020 [(15)](fontes.md) | O GPT-3 fez muitas tarefas novas a partir de poucos exemplos no pedido | Foi mal em algumas tarefas, e é um modelo antigo |
| Min e outros, 2022 [(16)](fontes.md) | O formato e o tipo de texto do exemplo pesaram mais do que a resposta certa, em 12 modelos | Só classificação e múltipla escolha |
| Zhao e outros, 2021 [(17)](fontes.md) | Trocar os exemplos, ou só a ordem deles, mudou muito o acerto | GPT-3 e GPT-2 |
| Cheng e outros, 2025 [(18)](fontes.md) | Em modelos mais novos, exemplos de raciocínio não melhoraram a conta e serviram para acertar o formato | Só matemática, com foco na família Qwen2.5 |
| SkillsBench, 2026 [(19)](fontes.md) | Skills escritas por pessoas aumentaram o acerto em 16,2 pontos, em média. As que a própria IA escreveu não ajudaram, em média | Não mede os exemplos em separado |

Nossa leitura: exemplo ajuda muito a acertar **formato e tom**, e pouco a **raciocinar melhor**. Não achamos um estudo que meça só o efeito dos exemplos dentro de uma skill. O último da tabela reforça a entrevista por outro caminho: o que vale é o conhecimento que a pessoa traz.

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
