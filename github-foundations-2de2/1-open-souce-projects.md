# Contribuindo para projetos open source

> **Open source** permite que qualquer pessoa use, modifique e distribua o código conforme a licença do projeto. Corrigir um link quebrado no README já conta como contribuição.

## 01 · Como escolher um projeto

Comece por um projeto que você já usa ou pesquise por tópicos no GitHub. Confira se os mantenedores respondem às issues e revisam pull requests recentes.

| Arquivo | O que consultar |
| --- | --- |
| `README.md` | Objetivo do projeto e como começar |
| `LICENSE` | Permissões e condições de uso, modificação e distribuição |
| `CONTRIBUTING.md` | Como preparar o ambiente, testar e enviar alterações |
| `CODE_OF_CONDUCT.md` | Regras de convivência da comunidade |

## 02 · Como encontrar uma tarefa

- **`good first issue`** — indica uma tarefa adequada para quem está começando no projeto.
- **`help wanted`** — indica que os mantenedores estão pedindo ajuda.

Antes de começar, veja se alguém já assumiu a issue e comente o que pretende fazer. Se encontrou um bug ou quer sugerir uma melhoria, procure discussões anteriores e abra uma issue se o assunto for novo.

## 03 · Fork e Pull request

Crie um **fork** para ter uma cópia do repositório na sua conta. Clone o fork e crie uma branch para a alteração.

```sh
git clone <URL_DO_FORK>
cd <PASTA_DO_PROJETO>
git checkout -b corrigir-link-readme
```

Depois de corrigir e conferir o link, faça o commit e envie a branch para o fork.

```sh
git add README.md
git commit -m "Corrija o link de instalação no README"
git push -u origin corrigir-link-readme
```

No GitHub, clique em **Compare & pull request**. Confira se a branch de origem é a do seu fork e se o destino é a branch indicada pelo projeto original.

## 04 · Como descrever e revisar as alterações

- **Commit** — use um verbo no imperativo, comece com maiúscula e evite ponto final. Tente limitar o título a 50 caracteres.
- **Pull request (PR)** — siga o modelo do projeto, explique o que mudou e por quê, e vincule a issue correspondente.
- **Verificações automáticas** — se algum teste falhar, consulte os logs para entender o erro. Peça ajuda se precisar.
- **Revisão** — responda aos comentários e envie os ajustes com novos commits na mesma branch. O PR é atualizado automaticamente.

## 05 · Outras formas de participar

- Participe dos fóruns e canais do projeto ou apoie os mantenedores pelo **GitHub Sponsors**.
- Para compartilhar uma solução reutilizável, publique uma biblioteca, mantenha uma versão do projeto com a nova funcionalidade ou crie uma **GitHub Action** para automatizar uma tarefa. Considere a manutenção e o impacto das atualizações em quem usa seu código.