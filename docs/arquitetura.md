# Arquitetura

Esta página é para quem quer ler ou mudar o código. Para usar o projeto, vá para [Como usar](06-como-usar.md).

## Visão geral

São duas skills independentes no mesmo plugin. A maior parte do projeto é texto que uma IA segue. Só existe código onde o resultado precisa ser igual todas as vezes: na conferência.

| Parte | Responsabilidade | O que ela esconde do resto |
|---|---|---|
| [`skills/montar`](../skills/montar/SKILL.md) | Entrevistar, decidir e escrever o arquivo | A tabela de decisão e os modelos |
| [`skills/conferir`](../skills/conferir/SKILL.md) | Conduzir a conferência e explicar o resultado | A ordem dos passos e como juntar os resultados |
| [`agents/leitor-desconfiado`](../agents/leitor-desconfiado.md) | Ler o alvo longe da conversa | Os arquivos suspeitos |
| [`.claude-plugin`](../.claude-plugin/plugin.json) e [`.antigravity-plugin`](../.antigravity-plugin/plugin.json) | Apresentar o plugin a cada ferramenta | O formato que cada uma exige |

Cada skill carrega primeiro só o nome e a descrição. O corpo entra na conversa quando ela é chamada, e a pasta `references/`, quando o passo precisa dela.

## O verificador por dentro

```mermaid
flowchart TD
    C[conferir.py<br/>entrada, veredito e relatório] --> O[origem.py<br/>pasta ou GitHub vira cópia local]
    C --> V[verificador.py<br/>roda o SkillSpector]
    C --> R[regras.py<br/>regras próprias]
    V --> R
    O --> G[(git)]
    V --> S[(SkillSpector)]
```

- `regras.py` não usa rede nem outro módulo. Recebe uma pasta e devolve achados.
- `origem.py` é o único que conhece o `git`, e `verificador.py`, o único que conhece o SkillSpector. Trocar um deles não mexe nas regras.
- `verificador.py` usa de `regras.py` só a função que limpa nomes de arquivo antes de mostrá-los.
- Tudo usa a biblioteca padrão do Python. Um verificador com muitas dependências seria mais uma coisa para conferir.

O código de saída (0, 1, 2 ou 3) é o contrato público e está em [Como usar](06-como-usar.md#só-o-verificador-no-terminal).

## O alvo é hostil

| Risco | Proteção | Onde |
|---|---|---|
| Baixar já executar algo | `git` sem ganchos, sem links simbólicos e só por https | `origem.py` |
| O SkillSpector receber suas chaves | Só uma lista curta de variáveis passa para ele | `verificador.py` |
| Uma versão nova trazer problema | Versão fixa e dependências até uma data | `verificador.py` |
| A ordem escondida chegar à conversa | O relatório não copia o trecho e limpa os nomes | `conferir.py`, `regras.py` |
| O leitor ser convencido pelo alvo | Ele só lê, e a resposta dele é tratada como dado | `agents/`, `SKILL.md` |
| Uma parte falhar em silêncio | O que não rodou vira "leia antes" | `conferir.py` |

O leitor do plugin só existe no Claude Code. Nas outras ferramentas, a skill pede um subagente de leitura e entrega a ele a [lista de perigos](../skills/conferir/references/perigos.md). O motivo está em [Decisões](decisoes.md#o-agente-leitor-só-carrega-no-claude-code).

O que continua fora do alcance está em [Segurança](05-seguranca.md).

## Diferenças entre as ferramentas

| | Claude Code | Antigravity | Codex |
|---|---|---|---|
| Instalação | Plugin | Plugin | Cópia das pastas |
| Quem faz a leitura isolada | `leitor-desconfiado` | Subagente de leitura da própria ferramenta | Subagente comum, sem garantia de que só leia, ou você |
| SkillSpector na conferência | Roda | Bloqueado pela proteção: o resultado vira "leia antes" | Roda, se você aprovar internet e o cache do `uv` |
| Testado em uso | Sim | Sim, no terminal, em 31/12/2026 | Sim, no terminal, em 31/12/2026, chamando pelo nome |

## Como a qualidade é conferida

| Camada | O que prova | Quando roda |
|---|---|---|
| [`tests/test_conferir.py`](../tests/test_conferir.py) | Amostras maliciosas são barradas, textos inocentes passam e falhas não viram aprovação | Todo pull request |
| [`tests/test_repositorio.py`](../tests/test_repositorio.py) | Manifestos na mesma versão e links dos documentos sem quebra | Todo pull request |
| Os mesmos testes com `COM_SKILLSPECTOR=1` | A ligação com o SkillSpector real funciona | À mão, porque usa internet |
| [`tests/test_avaliar.py`](../tests/test_avaliar.py) | A nota da avaliação não aceita resposta pela metade | Todo pull request |
| [`evals/avaliar.py`](../evals/avaliar.py) | Em sessões reais, as skills são encontradas, entrevistam e dão o resultado certo | À mão, porque gasta tokens |
| [Gitleaks](../.github/workflows/segredos.yml) | Nenhuma chave entrou no histórico | Todo pull request |

As amostras maliciosas são montadas em pasta temporária durante o teste. Nenhuma fica pronta no repositório para ser instalada por engano.
