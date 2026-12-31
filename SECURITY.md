# Segurança

## Avisar sobre uma falha

Não abra issue pública. Use [Report a vulnerability](https://github.com/pablostefan/agente-ou-skill/security/advisories/new), que só quem mantém o projeto consegue ler. Conte o que acontece, como repetir e qual versão ou commit você usou.

Só a versão mais recente recebe correção.

## O que conta como falha

| Conta | Não conta |
|---|---|
| O verificador executar algo do alvo | Um alarme falso. Abra uma issue comum |
| O relatório levar uma ordem escondida para a conversa | Um ataque novo que passa sem aviso. É um limite conhecido, e a amostra ajuda: mande pelo canal privado |
| Uma análise incompleta aparecer como "nada encontrado" | Uma falha do SkillSpector. Avise a [NVIDIA](https://github.com/NVIDIA/skillspector) |
| Uma chave do seu computador chegar ao SkillSpector pelas variáveis de ambiente | |

O que o verificador promete e o que ele não alcança está em [Segurança, no guia](docs/05-seguranca.md).
