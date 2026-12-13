# Introdução ao Git

> **GitHub Foundations** · Parte `1/2`

### Navegação

- [01 · Conceitos](#01--conceitos)
- [02 · Configuração](#02--configuração)
- [03 · Fluxo de trabalho](#03--fluxo-de-trabalho)
- [04 · Histórico e diferenças](#04--histórico-e-diferenças)
- [05 · Branches](#05--branches)

---

## 01 · Conceitos

| Termo                                   | Significado |
| --------------------------------------- | --- |
| **VCS**                                 | Sistema de controle de versão. |
| **SCM**                                 | Gerenciamento de configuração de software. |
| **Árvore de trabalho**                  | Conjunto de arquivos e diretórios do projeto que você pode editar. |
| **Área de preparação** (*staging area*) | Conjunto de alterações selecionadas para o próximo commit. |
| **Hash**                                | Identificador calculado a partir do conteúdo de um objeto. O Git usa SHA-1 (160 bits) ou SHA-256 (256 bits). |
| **Branch**                              | Linha de desenvolvimento. No GitHub, a branch padrão costuma se chamar `main`. |
| **HEAD**                                | Referência que normalmente aponta para a branch atual. Também pode apontar diretamente para um commit. |
| **Remoto**                              | Referência a outro repositório Git. Ao clonar um repositório, o Git geralmente cria um remoto chamado `origin`. |

### Os quatro tipos de objeto

| Objeto   | O que armazena |
| -------- | --- |
| `blob`   | O conteúdo de um arquivo. |
| `tree`   | Os nomes e as referências aos arquivos e subdiretórios de um diretório. |
| `commit` | Uma referência à árvore do projeto, informações de autoria, mensagem e referências aos commits anteriores, quando existem. |
| `tag`    | Uma referência a um objeto e metadados de uma tag anotada, como nome, mensagem e assinatura opcional. |

---

## 02 · Configuração

O comando `git` aceita subcomandos como `pull` e `push`, além de opções como `--global`.

| Comando | Função |
| --- | --- |
| `git --version` | Exibe a versão instalada. |
| `git --help` | Abre a ajuda. |
| `git config --global user.name "First Last"` | Define o nome do autor dos commits. |
| `git config --global user.email "me@example.com"` | Define o e-mail do autor. |

> [!TIP]
> Para configurar apenas o repositório atual, troque `--global` por `--local`.

---

## 03 · Fluxo de trabalho

### Começar um projeto

| Comando                       | Quando usar |
| ----------------------------- | --- |
| `git init`                    | Para iniciar um repositório no diretório atual. |
| `git clone <url-repositório>` | Para criar uma cópia local de um repositório existente. |

### Registrar alterações

1. `git add src/` prepara as alterações da pasta `src/`.
2. `git status` mostra o que já foi preparado e o que ficou de fora.
3. `git diff --staged` compara as alterações preparadas com o commit atual.
4. `git commit -m "Atualiza os arquivos de src"` registra as alterações preparadas com a mensagem indicada por `-m`.

---

## 04 · Histórico e diferenças

### Consultar o histórico

| Comando             | Resultado |
| ------------------- | --- |
| `git log`           | Histórico detalhado dos commits. |
| `git log --oneline` | Resumo com um commit por linha. |
| `git log --graph`   | Diagrama que mostra como as linhas de desenvolvimento se separam e se unem. |

### Comparar versões

| Comando                | O que compara |
| ---------------------- | --- |
| `git diff`             | A árvore de trabalho e a área de preparação. |
| `git diff HEAD~1`      | O commit anterior e a árvore de trabalho atual, incluindo alterações locais em arquivos rastreados. |
| `git diff HEAD~1 HEAD` | O commit anterior e o atual, sem incluir alterações locais. |

Para consultar uma versão anterior, use `git checkout <hash-do-commit>`. O Git atualiza os arquivos da árvore de trabalho e o `HEAD` passa a apontar diretamente para esse commit.

---

## 05 · Branches

| Ação                                     | Comando |
| ---------------------------------------- | --- |
| Listar branches locais                   | `git branch --list` |
| Criar uma branch sem mudar para ela      | `git branch fix-incomplete-high-score` |
| Mudar para a nova branch                 | `git checkout fix-incomplete-high-score` |
| Criar e mudar em um só comando           | `git checkout -b fix-incomplete-high-score` |
| Voltar para a branch principal           | `git checkout main` |
| Excluir a branch local após a integração | `git branch --delete fix-incomplete-high-score` |
