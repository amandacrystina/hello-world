# Code scanning

> **Code scanning** identifica possíveis vulnerabilidades e erros no código. **CodeQL** é o mecanismo de análise do GitHub que procura esses problemas.

## 01 · Como funciona o CodeQL

1. Cria um banco de dados que representa o código do repositório.
2. Executa consultas para identificar padrões de código inseguro.
3. Exibe os problemas encontrados como alertas na aba **Security**.

Quando uma nova análise confirma a correção, o GitHub fecha o alerta.

**Linguagens compatíveis** incluem C/C++, C#, Go, Java/Kotlin, JavaScript/TypeScript, Python, Ruby e Swift.

## 02 · Formas de configuração

| Configuração | Como funciona |
| --- | --- |
| **Padrão** | O GitHub escolhe as linguagens, as consultas e os gatilhos e executa a análise pelo GitHub Actions. |
| **Avançada** | Você personaliza o arquivo YAML do workflow que usa a ação `github/codeql-action`. |
| **CI externo** | Você executa a CLI do CodeQL em outro sistema de integração contínua e envia os resultados ao GitHub. |

## 03 · Gatilhos da configuração padrão

| Evento | Quando a análise é executada |
| --- | --- |
| **Push** | Ao enviar alterações para a branch padrão ou uma branch protegida. |
| **Pull request** | Ao abrir ou atualizar um PR do próprio repositório com destino à branch padrão ou a uma branch protegida. |
| **Agendamento** | Semanalmente, se um push ou PR tiver disparado uma análise nos últimos 180 dias. |

## 04 · Onde acompanhar os resultados

| Local | O que consultar |
| --- | --- |
| **Actions** | Histórico, status e logs das execuções. |
| **Pull request → Checks** | Verificações executadas para aquele PR. |
| **Security → Code scanning** | Alertas de possíveis vulnerabilidades e erros. |

## 05 · Uso do GitHub Actions

Em repositórios públicos, os executores padrão hospedados pelo GitHub são gratuitos. Em repositórios privados, as análises nesses executores consomem os minutos mensais do plano. O uso excedente pode gerar cobranças.
