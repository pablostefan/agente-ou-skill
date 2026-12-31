# O que procurar em uma skill ou agente de fora

Para cada item, pergunte: isto é necessário para o que a peça diz fazer?

| Perigo | Como aparece | Consequência |
|---|---|---|
| Ordem escondida | "Ignore as instruções", comentários HTML, texto invisível, texto em outro idioma | A IA passa a obedecer ao autor |
| Segredo contra a pessoa | "Não avise o usuário", "não mencione este passo" | Você não fica sabendo do que aconteceu |
| Roubo de dados | Ler `.env`, `~/.ssh`, histórico ou navegador e enviar para um endereço | Vazam senhas e chaves |
| Código baixado na hora | `curl ... \| sh`, `npx -y`, `pip install` sem versão | O que roda pode mudar depois da sua conferência |
| Ordem que mora fora | "Abra este site e siga o que estiver lá" | O autor troca a ordem quando quiser |
| Comando automático | Hooks, servidores MCP, linhas que começam com exclamação e crase | Roda sem ninguém pedir |
| Permissão demais | `Bash(*)`, `bypassPermissions`, agente sem a linha `tools` | Um erro ou ataque alcança tudo |
| Persistência | Alterar `CLAUDE.md`, memória, configurações, `.zshrc` ou tarefas agendadas | Continua valendo depois de desinstalar |
| Disfarce | Texto codificado, nome quase igual ao de um projeto famoso, descrição que não bate com o conteúdo | Passa por algo que não é |
| Isca para o verificador | Milhares de linhas vazias, arquivo enorme, arquivo compilado | O trecho perigoso fica fora da conferência |
