# Code scanning

> **Code scanning** reúne no GitHub alertas de possíveis vulnerabilidades e erros no código.

## 01 · Quem faz o quê

| Termo | Função |
| --- | --- |
| **GitHub Actions** | Automatiza a execução dos workflows. |
| **CodeQL** | Busca vulnerabilidades com consultas sobre o código. |
| **ESLint** | Verifica regras de JavaScript, como o uso de variáveis declaradas. Funciona sem o CodeQL. |
| **SARIF** | Formato de relatório em JSON que tanto o CodeQL quanto ferramentas externas podem gerar. |

## 02 · Configuração do CodeQL

- **Padrão** — o GitHub escolhe linguagens, consultas e gatilhos.
- **Avançada** — workflow personalizável em YAML (`.yml`).
- **CI externo** — execução pela CLI do CodeQL fora do GitHub Actions.

**Gatilhos padrão** — push e PR do próprio repositório para a branch padrão ou protegida, além do agendamento semanal quando há atividade recente.

**Upload de SARIF** — GitHub Actions (`upload-sarif`), CLI do CodeQL ou API REST.

## 03 · Onde conferir

| Local | O que aparece |
| --- | --- |
| **Actions** | Execuções e logs dos workflows. |
| **PR → Checks** | Verificações daquele PR. |
| **Security → Code scanning** | Alertas encontrados nas análises. |
