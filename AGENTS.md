# Agente ou skill

Plugin em português que ajuda uma pessoa leiga a escolher entre skill, agente e outras peças, montar a escolhida e conferir o que vem de fora. Estas regras valem para Claude Code, Codex e Antigravity.

## O que ler (só o que a tarefa pede)
- `docs/arquitetura.md`: partes, dependências e fluxo do verificador. Leia antes de mudar código.
- `docs/decisoes.md`: por que é assim. Leia antes de trocar uma escolha e registre a nova.
- `docs/parceria.md`: siga em mudança de várias etapas ou troca de ferramenta. Planos em `docs/planos/`.
- `ESTADO.md`: onde o trabalho parou. Fica só na máquina de quem mantém.

## Regras do projeto
- Mudança vai em branch e PR, com `testes` e `segredos` verdes. Depois do merge, apague a branch também na sua máquina.
- Quem usa é leigo: explique cada termo na primeira vez, em uma frase.
- Afirmação sobre ferramenta ou segurança precisa de fonte em `docs/fontes.md`. Número só entra se foi medido, com o tamanho da amostra.
- Só diga que funciona em uma ferramenta depois de testar nela.
- O projeto não usa segredos. Se passar a usar, eles ficam em `.env`, fora do Git.

## Verificador
- Nada do alvo é executado, nem para testar.
- O relatório mostra arquivo, linha e motivo, nunca o trecho suspeito.
- Falha ou análise incompleta nunca vira "nada encontrado". O pior resultado vence.
- Nunca escreva que uma skill "é segura".
- Regra nova chega com uma amostra que falha sem ela e um texto inocente que continua passando.
- O SkillSpector fica em versão fixa. Para atualizar, mude a versão e a data em `verificador.py` e rode os testes com ele ligado.

## Módulos
- Organize por funcionalidade: `skills/montar` e `skills/conferir` não dependem uma da outra.
- Em `skills/conferir/scripts`, a entrada é `conferir.py`. As dependências seguem o desenho de `docs/arquitetura.md`, sem ciclo.
- Só a biblioteca padrão do Python. Dependência ou módulo novo exige dizer no PR que decisão ele esconde e por que é necessário.

## Comandos
- Testar, sem internet: `python3 -m unittest discover -s tests`
- Testar com o SkillSpector: `COM_SKILLSPECTOR=1 python3 -m unittest discover -s tests`
- Validar o plugin: `claude plugin validate .` e `agy plugin validate .` (o erro sobre `leitor-desconfiado` é esperado, veja `docs/decisoes.md`)
- Medir as skills em sessões reais (gasta tokens): `python3 evals/avaliar.py claude`, ou `codex` ou `antigravity`
- Não há build nem instalação. Precisa de Python 3.12 ou mais novo.
