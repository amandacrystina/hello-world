# Introdução ao GitHub

> **GitHub Foundations** · Parte `2/2`

### Navegação

- [01 · Repositórios, Gists e wikis](#01--repositórios-gists-e-wikis)
- [02 · Estados dos arquivos](#02--estados-dos-arquivos)
- [03 · GitHub Flow](#03--github-flow)
- [04 · Gitflow](#04--gitflow)
- [05 · Issues e Discussions](#05--issues-e-discussions)

---

## 01 · Repositórios, Gists e wikis

| Recurso | Para que serve | Como usar |
| --- | --- | --- |
| **Repositório** | Guarda os arquivos do projeto e o histórico de alterações. | Clone com `git clone <url-do-repositório>`. |
| **Gist** | Compartilha trechos de código ou anotações em um pequeno repositório Git. | Clone com `git clone https://gist.github.com/<id-do-gist>.git`. |
| **Wiki** | Reúne a documentação detalhada do projeto. | Deixe a apresentação no `README.md` e use a wiki para guias e tutoriais. |

> **Atenção:** qualquer pessoa com o link pode acessar um Gist secreto. Evite incluir senhas, tokens ou dados privados.

---

## 02 · Estados dos arquivos

Um arquivo **não rastreado** (*untracked*) ainda está fora do controle de versão. Ao executar `git add <arquivo>`, o Git passa a rastreá-lo e prepara seu conteúdo para o próximo commit.

| Estado de um arquivo rastreado | Significado |
| --- | --- |
| **Não modificado** (*unmodified*) | O conteúdo é o mesmo do último commit. |
| **Modificado** (*modified*) | Há alterações que ainda não foram preparadas. |
| **Preparado** (*staged*) | Há alterações selecionadas para o próximo commit. |

Um **commit** registra a versão preparada no histórico, com identificador, autoria, data e hora. Se você editar o arquivo depois de prepará-lo, ele pode ter alterações preparadas e outras ainda não preparadas ao mesmo tempo.

---

## 03 · GitHub Flow

A equipe trabalha em branches curtas e integra as mudanças à branch principal assim que elas passam pela revisão e pelos testes.

1. Crie uma **branch** para trabalhar sem alterar a principal.
2. Faça os commits e envie a branch ao GitHub.
3. Abra um **pull request (PR)** para propor a integração e receber comentários.
4. Ajuste o código, confira os testes e faça o **merge** após a aprovação.

> **Boa prática após o merge**  
> Exclua a branch concluída para evitar o acúmulo de branches desatualizadas. No GitHub, use **Delete branch**. Para remover a cópia local, atualize a branch principal antes da exclusão.

```bash
git switch main
git pull --ff-only
git branch -d nome-da-branch
```

---

## 04 · Gitflow

O Gitflow separa o desenvolvimento da preparação de versões. É útil para lançamentos agendados ou para manter várias versões em produção, mas exige gerenciar mais branches que o GitHub Flow.

![Diagrama do Gitflow com branches de produção, desenvolvimento, funcionalidades, releases e correções urgentes](../img/gitflow.png)

| Branch | Função | Outros nomes usados por equipes |
| --- | --- | --- |
| `master` | Mantém o código pronto para produção. | `main`, `prod` |
| `develop` | Reúne mudanças da próxima versão. | `dev`, `development` |
| `feature/*` | Isola o desenvolvimento de uma funcionalidade. | `feat/*` se o projeto aceitar |
| `release/*` | Permite testar e ajustar uma versão antes do lançamento. | `stage`, `staging` quando usados para essa etapa |
| `hotfix/*` | Corrige um problema urgente em produção. | `emergency-fix/*` |

> **Prefira `feature/` a `feat/`.** Confira o padrão do projeto antes de criar a branch. Em equipes que exigem `feature/`, os revisores podem fechar o PR só por causa do prefixo.

Uma branch fixa de homologação como `stage` pode receber várias versões, enquanto uma `release/*` costuma existir para um único lançamento.

> **Atenção ao rebase e ao squash**  
> O Gitflow clássico usa commits de merge para mostrar onde as branches se juntaram. O `rebase` reescreve o histórico dos commits reaplicados, e o `squash` agrupa vários commits em um só. Antes de usá-los, confira se a equipe precisa preservar o histórico das integrações.

---

## 05 · Issues e Discussions

| Recurso | Quando usar | Exemplo |
| --- | --- | --- |
| **Issues** | Acompanhar tarefas, bugs ou sugestões que exigem uma ação. | Corrigir o erro ao redefinir a senha. |
| **Discussions** | Tirar dúvidas, explorar ideias e ouvir a comunidade. | Como podemos simplificar a recuperação de senha? |

**Issues** podem ser criadas no repositório ou a partir de uma tarefa, um rascunho no Projects, um comentário em uma issue ou PR, uma linha de código ou uma URL com campos preenchidos.

**Discussions** seguem a visibilidade do repositório. Depois de habilitar o recurso nas configurações, organize as conversas por categorias, como *Perguntas e respostas* e *Ideias*.
