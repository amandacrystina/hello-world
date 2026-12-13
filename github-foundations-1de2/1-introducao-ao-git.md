# 🌱 Introdução ao Git

> **GitHub Foundations** · Parte `1/2` · Caderno de estudos

### 🧭 Navegação

- 📚 [01 · Conceitos](#01--conceitos)
- ⚙️ [02 · Configuração](#02--configuração)
- 🛠️ [03 · Fluxo de trabalho](#03--fluxo-de-trabalho)
- 🔎 [04 · Histórico e diferenças](#04--histórico-e-diferenças)
- 🌿 [05 · Branches](#05--branches)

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

### 📦 Os quatro tipos de objeto

| Objeto   | O que armazena |
| -------- | --- |
| `blob`   | O conteúdo de um arquivo. |
| `tree`   | Os nomes e as referências aos arquivos e subdiretórios de um diretório. |
| `commit` | Uma referência à árvore do projeto, informações de autoria, mensagem e referências aos commits anteriores, quando existem. |
| `tag`    | Uma referência a um objeto e metadados de uma tag anotada, como nome, mensagem e assinatura opcional. |

**Fazer um commit** significa registrar no histórico do projeto as alterações que você preparou.

---

## 02 · Configuração

Em `git log --oneline`, **git** é o comando, **log** é o subcomando e **--oneline** é uma opção. Outros exemplos de subcomandos são `pull` e `push`.

### Consultar a versão e a ajuda

```bash
git --version
git --help
```

### 👤 Definir nome e e-mail

```bash
git config --global user.name "First Last"
git config --global user.email "me@example.com"
```

> [!TIP]
> Para usar um nome ou e-mail diferente em um único projeto, execute os comandos dentro do repositório e troque `--global` por `--local`.

---

## 03 · Fluxo de trabalho

### Começar um projeto

| Comando                       | Quando usar |
| ----------------------------- | --- |
| `git init`                    | Para iniciar um repositório no diretório atual. |
| `git clone <url-repositório>` | Para criar uma cópia local de um repositório existente. |

### Registrar alterações

```text
Arquivos editados       Área de preparação       Histórico
       │                        │                    │
       └──── git add ──────────►│                    │
                                └── git commit ─────►│
```

```bash
git add src/
git status
git diff --staged
git commit -m "Atualiza os arquivos de src"
```

- `git add src/` prepara as alterações na pasta `src/`.
- `git status` mostra quais alterações já estão preparadas e quais ainda ficaram de fora.
- `git diff --staged` permite revisar o que vai entrar no commit.
- `git commit` registra as alterações preparadas. A opção `-m` define a mensagem.

---

## 04 · Histórico e diferenças

### Consultar o histórico

| Comando             | Resultado |
| ------------------- | --- |
| `git log`           | Histórico detalhado dos commits. |
| `git log --oneline` | Resumo com um commit por linha. |
| `git log --graph`   | Diagrama que mostra como as linhas de desenvolvimento se separam e se unem. |

### 🔍 Comparar versões

| Comando                | O que compara |
| ---------------------- | --- |
| `git diff`             | A árvore de trabalho e a área de preparação. |
| `git diff --staged`    | A área de preparação e o commit atual. |
| `git diff HEAD~1`      | O commit anterior e a árvore de trabalho atual, incluindo alterações locais em arquivos rastreados. |
| `git diff HEAD~1 HEAD` | O commit anterior e o atual, sem incluir alterações locais. |

Para consultar uma versão anterior, use `git checkout <hash-do-commit>`. O Git atualiza os arquivos da árvore de trabalho e o `HEAD` passa a apontar diretamente para esse commit.

---

## 05 · Branches

| Ação                                     | Comando |
| ---------------------------------------- | --- |
| Listar branches locais                   | `git branch --list` |
| Criar uma branch                         | `git branch fix-incomplete-high-score` |
| Mudar para a nova branch                 | `git checkout fix-incomplete-high-score` |
| Voltar para a branch principal           | `git checkout main` |
| Excluir a branch local após a integração | `git branch --delete fix-incomplete-high-score` |

> [!NOTE]
> Criar uma branch com `git branch` mantém você na branch atual. Use `git checkout` para mudar de branch.

---

### 🧠 Revisão rápida

<details>
<summary>Como conferir o que vai entrar no próximo commit?</summary>

Use `git diff --staged` para revisar as alterações preparadas.

</details>

<details>
<summary>Como criar uma branch e mudar para ela em um só comando?</summary>

```bash
git checkout -b fix-incomplete-high-score
```

A opção `-b` cria a branch antes de mudar para ela.

</details>
