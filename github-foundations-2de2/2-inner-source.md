# InnerSource

> **InnerSource** é a prática de aplicar os princípios de colaboração do open source dentro de uma organização, mantendo o acesso ao código restrito ao público autorizado.

## 01 · Por que usar InnerSource?

- **Reutilização de código** — as equipes conseguem encontrar soluções que outras já desenvolveram.
- **Colaboração entre equipes** — se uma equipe encontra um bug na API de outra, pode propor a correção por pull request (PR) e pedir a revisão dos responsáveis.
- **Padronização** — práticas comuns de documentação, testes e revisão facilitam a participação em outros projetos.

## 02 · Visibilidade e permissões

A **visibilidade** define quem pode ver o repositório. As **permissões** definem o que cada pessoa ou equipe pode fazer nele.

| Visibilidade | Quem pode ver |
| --- | --- |
| Público | Qualquer pessoa |
| Interno | Membros da empresa no GitHub Enterprise |
| Privado | Proprietário e pessoas ou equipes com acesso concedido |

| Permissão | O que permite fazer |
| --- | --- |
| **Read** | Ler o código e participar de discussões |
| **Triage** | Gerenciar issues e PRs sem acesso de escrita ao código |
| **Write** | Enviar alterações com `git push` |
| **Maintain** | Gerenciar o repositório com restrições a ações sensíveis |
| **Admin** | Ter controle total, inclusive para excluir o repositório |

## 03 · Como facilitar a descoberta do projeto

Use um nome descritivo, como `warehouse-api`, escreva uma descrição curta e indique a licença. Divulgue o projeto nos canais internos da empresa.

O **README.md** deve explicar para que serve o projeto, como executá-lo e quais são os pré-requisitos e dependências. Exemplos de uso e links para demonstrações ajudam outras equipes a avaliar a solução.

Se houver mais de um README, o GitHub prioriza o da pasta `.github/`, depois o da raiz e, por último, o de `docs/`.

## 04 · Como organizar as contribuições

- **`CONTRIBUTING.md`** — documenta o fluxo de trabalho, desde a criação da branch até os testes, a revisão e o merge. O GitHub exibe um link para essas orientações ao abrir issues e PRs.
- **`CODEOWNERS`** — define quais pessoas ou equipes devem revisar alterações em cada parte do projeto.
- **Modelos de issues e PRs** — padronizam as informações enviadas. Dois exemplos são `.github/ISSUE_TEMPLATE.md` e `.github/PULL_REQUEST_TEMPLATE.md`.
- **GitHub Discussions e Projects** — ajudam a discutir propostas e acompanhar o trabalho entre equipes.

Documente também como a equipe gerencia versões e implantações para que os colaboradores saibam quando suas mudanças podem chegar à produção.

## 05 · Como medir o sucesso

Acompanhe a evolução das equipes em relação às metas do projeto. Evite usar a quantidade de commits ou PRs para avaliar pessoas.

- **Fluxo de trabalho** — tempo até a revisão, tamanho dos PRs e quantidade de tarefas em andamento.
- **Colaboração** — número de colaboradores distintos, projetos que reutilizam o código e menções (`@mentions`) entre equipes.

## 06 · Links úteis

- [Awesome GitHub Templates](https://github.com/devspace/awesome-github-templates) — modelos de issues e pull requests.
- [Awesome Contributing](https://github.com/mntnr/awesome-contributing) — exemplos de guias para escrever o `CONTRIBUTING.md`.
- [Awesome README](https://github.com/matiassingers/awesome-readme) — exemplos de como apresentar e documentar um projeto.
- [IDEA Development Collaboration Best Practices](https://github.com/ideaconsult/etc/wiki/IDEA-Development-Collaboration-Best-Practices) — boas práticas de colaboração da equipe IDEA.
