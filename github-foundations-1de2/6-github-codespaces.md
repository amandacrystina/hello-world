# GitHub Codespaces

> **GitHub Codespaces** permite desenvolver na nuvem. Cada codespace tem um contêiner com uma cópia do repositório, as linguagens e as ferramentas do projeto.

## 01 · Criação e acesso

Há quatro formas de criar um codespace. Use um **modelo** para iniciar um projeto ou escolha uma **branch**, um **pull request aberto** ou um **commit** para explorar e testar o código naquela versão.

O GitHub aloca uma máquina virtual e armazenamento, cria o contêiner, conecta o editor e executa a configuração final. **Pré-compilações** antecipam parte desse trabalho para acelerar a criação.

![VS Code, IDEs JetBrains e terminal acessam o contêiner em uma máquina virtual no Azure](../img/codespaces.png)

## 02 · Ciclo de vida

| Ação | O que acontece |
| --- | --- |
| **Parar** | Interrompe os processos e mantém os arquivos. Só o armazenamento pode gerar custos. |
| **Retomar** | Reinicia o ambiente com os arquivos salvos. |
| **Recompilar** | Aplica mudanças na configuração do contêiner. Preserva os arquivos em `/workspaces` e descarta alterações fora desse diretório. |
| **Excluir** | Remove o ambiente e seus arquivos. A exclusão automática ocorre, por padrão, após 30 dias com o codespace parado. |

## 03 · Personalização

- **Contêiner de desenvolvimento** — define um ambiente reproduzível para a equipe.
- **Sincronização do VS Code** — mantém extensões, temas, configurações e atalhos entre o computador e os codespaces.
- **Dotfiles** — aplicam scripts e preferências pessoais do shell.
- **Editor padrão** — escolha VS Code no navegador ou desktop, JetBrains Gateway ou JupyterLab.
- **Recursos e prazos** — ajuste a região, o tipo de máquina, o tempo limite de inatividade e o prazo de exclusão automática. Reinicie o codespace após trocar o tipo de máquina.
