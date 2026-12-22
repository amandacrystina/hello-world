# Pull requests

> Uma **pull request (PR)** é uma proposta de integrar alterações de uma branch a outra. Ela reúne as mudanças, a discussão, as revisões e os resultados das verificações automáticas.

## 01 · Branches de origem e destino

A branch **compare** contém as alterações propostas. A branch **base** é o destino do merge.

## 02 · Estados de uma PR

| Estado | Significado |
| --- | --- |
| **Draft** | PR aberta em rascunho. O merge fica bloqueado e os responsáveis definidos em `CODEOWNERS` não recebem pedidos automáticos de revisão. |
| **Open** | A proposta continua ativa e pode receber comentários, revisões e novos commits. |
| **Closed** | A proposta foi encerrada sem integrar as alterações. |
| **Merged** | As alterações foram integradas à branch base. |

Use **Draft** quando quiser discutir a abordagem enquanto ainda faltam testes ou parte da implementação. Quando o trabalho estiver pronto para revisão, selecione **Ready for review**.

## 03 · Onde acompanhar a PR

| Aba | O que consultar |
| --- | --- |
| **Conversation** | Histórico da PR, discussão geral e feedback sobre a proposta. |
| **Commits** | Commits da branch de origem que ainda não estão na base. |
| **Checks** | Resultados de automações, como os testes do GitHub Actions. |
| **Files changed** | Comparação entre o antes e o depois (*diff*), com comentários em linhas específicas. |

**Assignees** são as pessoas responsáveis por acompanhar a PR e esclarecer dúvidas. **Reviewers** são as pessoas ou equipes convidadas a avaliar as mudanças.

## 04 · Como revisar uma PR

Em **Files changed**, você pode comentar em linhas específicas. Na própria PR, só pode usar **Comment**. Em PRs de outras pessoas, também pode aprovar (**Approve**) ou pedir ajustes (**Request changes**).

### Adicionar uma sugestão

Para uma correção pontual, como um erro de digitação, use **Add a suggestion** em um comentário de linha. O revisor propõe o trecho substituto e o autor pode usar **Apply suggestion** para criar um commit diretamente pelo GitHub. Esse commit atualiza a mesma PR.

## 05 · Verificações automáticas

A **integração contínua (CI)** pode executar testes, validar a formatação e verificar a segurança do código. O GitHub mostra os resultados na PR.

**Uma aprovação pode ser insuficiente para liberar o merge.** Se a proteção da branch exigir uma aprovação e testes bem-sucedidos, uma falha nos testes ainda bloqueia a integração.

**Boa prática** — Após o merge, exclua a branch de origem se ela não for mais necessária.
