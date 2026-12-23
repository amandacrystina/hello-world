# Histórico do repositório

> Para entender por que uma linha de código mudou, use o **Blame** para encontrar o último commit que a alterou. Depois, consulte a PR e as issues relacionadas para recuperar o contexto da decisão.

## 01 · Pesquisa e filtros

A **pesquisa global** permite buscar em todo o GitHub. A **pesquisa contextual** limita a busca ao local em que você está, como a aba de issues de um repositório.

| O que encontrar | Consulta |
| --- | --- |
| Issues abertas atribuídas a mim | `is:open is:issue assignee:@me` |
| PRs fechadas que eu criei | `is:closed is:pr author:@me` |
| PRs que mencionam “sidebar” nos comentários | `is:pr sidebar in:comments` |
| Bugs abertos da primeira sprint | `is:open is:issue label:bug milestone:"Sprint 1"` |

## 02 · Organização do trabalho

- **Labels** classificam issues e PRs por tipo, prioridade ou equipe.
- **Milestones** agrupam itens por meta, versão ou sprint e permitem acompanhar o progresso.
- **Assignees** indicam quem é responsável pelo trabalho. Na busca, `author:` identifica quem criou o item e `assignee:` identifica quem recebeu a tarefa.

## 03 · Investigação com git blame

O comando `git blame <arquivo>` e a opção **Blame** no GitHub mostram, para cada linha, o autor, a data e o commit da última alteração.

## 04 · Referências e menções

| Em um comentário | Efeito |
| --- | --- |
| `#2` | Cria um link para a issue ou PR de número 2 no repositório. |
| `Duplicate of #2` | Indica que a issue atual é duplicada da #2 e aponta para a discussão original. |
| `a1b2c3d` | Cria um link para o commit se o prefixo do SHA for único e reconhecido pelo GitHub. |
| `@usuario` | Menciona a pessoa para chamar sua atenção para a conversa. |
