# Code scanning

> **Code scanning** reúne no GitHub alertas de possíveis vulnerabilidades e erros no código.

## 01 · Quem faz o quê

| Termo | Função |
| --- | --- |
| **GitHub Actions** | Automatiza a execução dos workflows. |
| **CodeQL** | Faz análise estática (SAST) para detectar vulnerabilidades como injeção de SQL e XSS. |
| **ESLint** | Aplica regras ao JavaScript, como sinalizar variáveis sem uso. Funciona sem o CodeQL. |
| **SARIF** | Formato de relatório baseado em JSON usado pelo CodeQL e por outras ferramentas. |

**Upload de SARIF** — GitHub Actions (`upload-sarif`), CLI do CodeQL ou API REST.

## 02 · Configuração do CodeQL

- **Padrão** — o GitHub escolhe linguagens, consultas e gatilhos.
- **Avançada** — workflow em YAML no diretório `.github/workflows/`.
- **CI externo** — execução pela CLI do CodeQL fora do GitHub Actions.

**Ativação** — Settings → Advanced Security → Code scanning → CodeQL → Set up → Default → Enable CodeQL. Acompanhe a primeira execução em **Actions**.

**Query suites** — conjuntos de consultas. A `default` cobre os casos mais comuns. A `security-extended` inclui regras extras e pode gerar mais falsos positivos.

**Gatilhos padrão** — push ou PR do próprio repositório para a branch padrão ou protegida, mais análise semanal se algum desses eventos disparou uma análise nos últimos 180 dias.

## 03 · Personalização no YAML

| Chave | O que define |
| --- | --- |
| `branches` | No `push`, a branch que recebe os commits. No `pull_request`, a branch de destino. |
| `paths-ignore` | Pula o workflow se **todos** os arquivos alterados corresponderem aos padrões ignorados, como `**/*.md`. |
| `schedule` → `cron` | Executa por horário, sem depender de um novo commit. `20 14 * * 1` = segunda-feira às 14h20 UTC. |

## 04 · Resultados e alertas

| Onde conferir | O que aparece |
| --- | --- |
| **Actions** | Execuções e logs dos workflows. |
| **PR → Checks** | Verificações do PR. Por padrão, alertas de nível `Error` ou de segurança `High` ou `Critical` fazem o check falhar. |
| **Security → Code scanning** | Alertas e opções de correção ou descarte. |

- **Merge** — as regras do repositório definem se um check com falha bloqueia o merge.
- **Copilot Autofix** — revise e teste a correção sugerida.
- **Dismiss alert** — registre o motivo do descarte, como um falso positivo. A decisão vale para todas as branches.
