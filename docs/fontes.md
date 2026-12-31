# Fontes

Lidas em dezembro de 2026. As recomendações foram reescritas com as nossas palavras.

## Como criar agentes e skills

1. Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents). Fluxo e agente são coisas diferentes, e o ponto de partida é o mais simples.
2. Anthropic, [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills). Por que a skill abre aos poucos.
3. Anthropic, [Boas práticas para escrever skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). Descrição, tamanho, liberdade conforme o risco e testes.
4. Claude Code, [Visão geral das peças](https://code.claude.com/docs/en/features-overview), [skills](https://code.claude.com/docs/en/skills), [subagentes](https://code.claude.com/docs/en/sub-agents) e [plugins](https://code.claude.com/docs/en/plugins). Quando usar cada peça e o que cada campo faz.
5. OpenAI, [A practical guide to building AI agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/). Agente é para o que não cabe em regras, e um bem feito vem antes de vários.
6. Google Cloud, [Escolher um padrão para sistemas com agentes](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system). Compara os padrões por custo, demora e controle.
7. Microsoft, [Padrões de orquestração de agentes](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns). Use o menor nível de complexidade que atende.
8. [Especificação do Agent Skills](https://agentskills.io/specification) e [skills no Codex](https://learn.chatgpt.com/docs/build-skills). O formato comum entre ferramentas.

## Segurança

9. Snyk, [ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/), 05/02/2026. Estudo de 3.984 skills públicas. A empresa vende produto na área.
10. Trail of Bits, [The sorry state of skill distribution](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/), 03/06/2026. Como passar pelos verificadores de skills.
11. OWASP, [Agentic Skills Top 10](https://owasp.github.io/www-project-agentic-skills-top-10/top10.html). Os dez riscos mais importantes.
12. [arXiv 2604.02837](https://arxiv.org/abs/2604.02837). Classifica ataques a skills em sete categorias.
13. Anthropic, [Uso seguro de skills](https://support.claude.com/en/articles/15927065). Instale só de fonte confiável, porque a verificação não garante.

## Inspiração

- Matt Pocock, [skills](https://github.com/mattpocock/skills) (MIT). A entrevista em rodadas, com resposta sugerida.
- NVIDIA, [SkillSpector](https://github.com/NVIDIA/skillspector) (Apache-2.0). O verificador de base.
