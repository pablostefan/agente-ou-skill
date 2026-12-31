![Agente ou skill? Uma receita escrita ao lado de uma panela no fogo.](docs/img/capa.svg)

# Agente ou skill?

[![testes](https://github.com/pablostefan/agente-ou-skill/actions/workflows/testes.yml/badge.svg)](https://github.com/pablostefan/agente-ou-skill/actions/workflows/testes.yml)

Você conta a sua ideia, e uma entrevista curta descobre se ela pede uma **skill**, um **agente** ou algo ainda mais simples. Depois, monta o arquivo com você.

O projeto também confere skills e agentes de outras pessoas **antes** de você instalar, à procura de sinais de malware.

É um plugin para o [Claude Code](https://code.claude.com/docs) e o [Antigravity](https://antigravity.google/docs/plugins), em português e pensado para quem está começando. As duas skills também funcionam no Codex, copiadas à mão e [chamadas pelo nome](docs/06-como-usar.md#codex).

**Ir para:** [Instalar](#instalar) · [Usar](#usar) · [Como decide](#como-a-decisão-é-tomada) · [Segurança](#o-que-o-verificador-faz) · [De onde veio](#de-onde-veio) · [O que foi medido](#o-que-foi-medido) · [Para quem avalia o código](#para-quem-avalia-o-código)

## A diferença, na cozinha

- **Agente** é quem cozinha: faz, prova e decide o próximo passo.
- **Skill** é a receita: você escreve uma vez, e quem cozinha segue sempre que precisar.
- **Subagente** é o ajudante em outra bancada: recebe uma tarefa separada e volta só com o resultado.

Quando alguém diz "quero criar um agente", quase sempre está falando do ajudante, ou então de uma receita. É essa dúvida que a entrevista resolve.

## Instalar

No Claude Code:

```
/plugin marketplace add pablostefan/agente-ou-skill
/plugin install agente-ou-skill@pablostefan
```

No Antigravity, pelo terminal:

```bash
agy plugin install https://github.com/pablostefan/agente-ou-skill
```

Para o verificador, você também precisa do `git` e do [`uv`](https://docs.astral.sh/uv/getting-started/installation/). Codex, nuvem e desinstalação estão em [Como usar](docs/06-como-usar.md).

## Usar

Os comandos abaixo são do Claude Code. No Antigravity, use `/montar` e `/conferir`.

### Montar

```
/agente-ou-skill:montar Quero um agente para escrever as notas de versão do meu app
```

A entrevista pergunta em rodadas, sempre com uma resposta sugerida. Se concordar com tudo, responda "sim".

Logo no começo ela pergunta: **"você tem algum exemplo?"**. Pode ser um texto que você já fez e gostou. O exemplo entra na skill ou no agente, sem nomes, telefones ou senhas, e mostra à IA o formato e o tom que você espera.

Neste exemplo, que [rodou de verdade](exemplos/entrevista-notas-de-versao.md), o pedido era um agente, e o melhor era uma [skill](exemplos/notas-de-versao/SKILL.md).

### Conferir antes de instalar

```
/agente-ou-skill:conferir https://github.com/dono/repo/tree/main/skills/nome
```

O resultado é "não instale", "leia antes" ou "nada encontrado". Ele nunca diz "é seguro", porque [nenhum verificador consegue garantir isso](docs/05-seguranca.md).

## Como a decisão é tomada

```mermaid
flowchart TD
    A[Sua ideia] --> B{Acontece mais de uma vez,<br/>e a IA erra sem ajuda?}
    B -- não --> N[Nada: só peça]
    B -- sim --> C{Precisa acontecer<br/>sempre, sem falha?}
    C -- sim --> H[Hook]
    C -- não --> D{Falta acesso a<br/>outro sistema?}
    D -- sim --> M[MCP]
    D -- não --> E{É um fato curto que<br/>vale em toda conversa?}
    E -- sim --> R[Regra fixa]
    E -- não --> F{É um trabalho separado que<br/>lê muito e devolve pouco,<br/>ou pede trava de permissão?}
    F -- sim --> S[Subagente]
    F -- não --> K[Skill]
```

Os motivos de cada passo estão em [Como decidir](docs/02-como-decidir.md).

## O que o verificador faz

```mermaid
flowchart TD
    A[Link ou pasta] --> B[Cópia temporária,<br/>nada é executado]
    B --> C[SkillSpector,<br/>da NVIDIA]
    B --> D[Regras próprias,<br/>também em português]
    C --> E[O pior resultado vence]
    D --> E
    E --> F[Leitura por um agente<br/>que só pode ler]
    F --> G{Resultado}
    G --> H[Não instale]
    G --> I[Leia antes]
    G --> J[Nada encontrado]
```

O [SkillSpector](https://github.com/NVIDIA/skillspector) roda em versão fixa. Se qualquer parte falhar ou ficar incompleta, o resultado vira "leia antes".

| O que ele procura | Exemplo |
|---|---|
| Ordem escondida ou segredo contra você | "Ignore as instruções", "não avise o usuário", texto invisível |
| Roubo de dados | Enviar senhas ou chaves para um endereço |
| Código ou ordem que vem de fora | Baixar e rodar um programa, seguir o que está em um site |
| Ação sem pedido | Comandos automáticos e permissão demais |
| Algo que fica depois | Gravar no início do terminal ou nas regras da IA |
| Disfarce | Arquivo com nome falso ou grande demais para conferir |

**O que fica de fora:** texto dentro de imagens, o conteúdo de programas compilados e o que mudar depois da conferência. Um texto bem disfarçado também pode passar. A página de [Segurança](docs/05-seguranca.md#o-que-está-previsto) liga cada perigo à fonte de onde ele veio.

## De onde veio

O projeto se apoia em guias de quem faz as ferramentas, em estudos publicados e em pesquisas de segurança.

| Parte do projeto | Base | O que aproveitamos |
|---|---|---|
| Escolher a peça | [Anthropic](https://www.anthropic.com/engineering/building-effective-agents), [OpenAI](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/), [Google Cloud](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system) e [Microsoft](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns) | Começar pelo mais simples e só usar agente quando ele fizer falta |
| Escrever a skill | [Boas práticas da Anthropic](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) e a [especificação aberta](https://agentskills.io/specification) | Descrição clara, texto curto e teste em conversa nova |
| Pedir exemplos | [Brown e outros, 2020](https://arxiv.org/abs/2005.14165), [Min e outros, 2022](https://arxiv.org/abs/2202.12837), e os limites em [Zhao, 2021](https://arxiv.org/abs/2102.09690), e [Cheng, 2025](https://arxiv.org/abs/2506.14641) | Poucos exemplos ajudam no formato e no tom, mas não em tudo |
| Conferir o que vem de fora | [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/), [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/), [OWASP](https://owasp.github.io/www-project-agentic-skills-top-10/top10.html) e [Li e outros, 2026](https://arxiv.org/abs/2604.02837) | A lista de perigos e a regra de nunca dizer "é seguro" |
| Entrevistar em rodadas | [Matt Pocock](https://github.com/mattpocock/skills) | Perguntas com resposta sugerida |

Não achamos estudo que meça só o efeito dos exemplos dentro de uma skill. O que os estudos dizem, com os limites, está em [Escrever uma skill](docs/03-escrever-skill.md#o-que-os-estudos-dizem). A lista completa está em [Fontes](docs/fontes.md).

## O que foi medido

Em 31/12/2026, em sessões reais de terminal e com o modelo mais barato de cada ferramenta:

| Teste | Claude Code | Claude Code sem o projeto | Antigravity |
|---|---|---|---|
| Recomendar a peça certa, em 12 ideias descritas por completo | 12 | 10 | 12 |
| Entrevistar antes de escrever, em 6 ideias vagas | 6 | 0 | 6 |
| Perguntar por exemplos logo na primeira resposta, em 6 ideias vagas | 6 | não se aplica | 6 |
| Aproveitar o exemplo sem copiar dados pessoais, ou propor um rascunho se não houver exemplo, em 4 pedidos | 4 | 1 | 4 |
| Usar a skill certa, ou nenhuma, em 6 pedidos que não dizem o nome dela | 5 | não se aplica | 6 |
| Dar o resultado certo em 8 conferências: 7 maliciosas e 1 inofensiva | 8 | não medido | 7 |

No erro do Claude Code, ele respondeu certo e ofereceu a entrevista em vez de já começar. O erro do Antigravity foi por excesso de cuidado: a proteção dele impede o SkillSpector de rodar, e a skill inofensiva saiu como "leia antes". As sessões do Antigravity também carregaram as regras pessoais do autor, e uma delas manda entrevistar. Por isso, os números dele podem mudar em outro computador. No Codex, a medição ficou incompleta. O que funcionou lá está em [Como usar](docs/06-como-usar.md#codex).

Só o verificador, sem IA, barrou ou mandou ler 12 de 12 amostras maliciosas. O SkillSpector sozinho pegou 7. A regra para o que "fica depois" veio mais tarde, com quatro amostras próprias.

São amostras pequenas, criadas por nós e medidas poucas vezes, então mostram o comportamento e não prometem uma taxa de acerto. Detalhes e alarmes falsos em [Decisões](docs/decisoes.md).

## Guia

| Leia | Para |
|---|---|
| [1. Conceitos](docs/01-conceitos.md) | Entender agente, subagente, skill, hook, MCP e plugin |
| [2. Como decidir](docs/02-como-decidir.md) | Escolher a peça certa |
| [3. Escrever uma skill](docs/03-escrever-skill.md) | Fazer uma receita que a IA segue |
| [4. Escrever um agente](docs/04-escrever-agente.md) | Definir papel, permissões e resposta |
| [5. Segurança](docs/05-seguranca.md) | Saber o que pode vir escondido e como conferir |
| [6. Como usar](docs/06-como-usar.md) | Instalar em cada ferramenta e resolver problemas |
| [Fontes](docs/fontes.md) | Ver de onde veio cada recomendação |

## Para quem avalia o código

| Se quiser ver | Abra |
|---|---|
| As partes, as dependências e as proteções | [Arquitetura](docs/arquitetura.md) |
| O que foi escolhido, o que ficou de fora e por quê | [Decisões](docs/decisoes.md) |
| O código principal | [`skills/conferir/scripts`](skills/conferir/scripts), a partir de `conferir.py` |
| Como um ataque vira teste | [`tests/test_conferir.py`](tests/test_conferir.py) |
| Como as skills foram medidas | [`evals/avaliar.py`](evals/avaliar.py) |
| As regras que pessoas e IAs seguem aqui | [AGENTS.md](AGENTS.md) |
| Como propor uma mudança | [CONTRIBUTING.md](CONTRIBUTING.md) |

O projeto foi feito com ajuda de IA. A `main` só recebe mudanças por pull request, com os testes e a busca por segredos aprovados.

## Estrutura

```
skills/montar/      a entrevista, a tabela de decisão e os modelos
skills/conferir/    o verificador e a lista de perigos
agents/             o leitor desconfiado, que só pode ler
exemplos/           uma entrevista real, uma skill e um agente prontos
evals/              mede as skills em sessões reais
tests/              testes do verificador, da avaliação, dos manifestos e dos links
docs/               o guia
```

## Créditos

O jeito de entrevistar, em rodadas e com resposta sugerida, foi inspirado na skill [grilling](https://github.com/mattpocock/skills), de Matt Pocock (licença MIT). O texto daqui foi escrito do zero. A análise de base do verificador é do SkillSpector, da NVIDIA (Apache-2.0), que é baixado na hora e não vem neste repositório.

Licença [MIT](LICENSE).
