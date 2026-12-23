# GitHub Copilot com Python

> O **GitHub Copilot** usa as instruções do seu prompt e o contexto do código para sugerir alterações.

## 01 · Ambiente de desenvolvimento

| Ferramenta | Função |
| --- | --- |
| FastAPI | Define as rotas da API e gera a documentação interativa em `/docs`. |
| Uvicorn | Servidor que executa a aplicação Python. |

## 02 · Engenharia de prompts

Um **prompt** é uma instrução que orienta o Copilot. Pode ser um comentário em um arquivo `.py` ou uma mensagem no Copilot Chat.

Para gerar uma rota de API, um prompt específico indica o **framework**, o **método HTTP**, a **entrada** e a **saída esperada**. No exemplo do módulo, uma rota `POST` em FastAPI recebe um texto em JSON e retorna sua soma de verificação (*checksum*).
