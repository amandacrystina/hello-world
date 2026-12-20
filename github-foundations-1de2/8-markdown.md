# Markdown

> Guia rápido de formatação para READMEs, issues e pull requests.

## 01 · Texto e ênfase

| Efeito | Sintaxe | Resultado |
| --- | --- | --- |
| Itálico | `*Olá, mundo!*` | *Olá, mundo!* |
| Negrito | `**Olá, mundo!**` | **Olá, mundo!** |
| Ambos na frase | `***Olá, mundo!***` | ***Olá, mundo!*** |
| Itálico só em “mundo” | `**Olá, *mundo*!**` | **Olá, *mundo*!** |
| Ênfase com sublinhados | `_um_ e __dois__` | _um_ e __dois__ |
| Riscado | `~~rascunho~~` | ~~rascunho~~ |
| Asteriscos literais | `\*texto\*` | \*texto\* |
| Código em linha | `` `git status` `` | `git status` |
| Quebra de linha | `antes<br>depois` | antes<br>depois |

## 02 · Títulos, links e imagens

```markdown
# Título
## Seção
### Subseção
###### Nível 6
```

| Tipo | Sintaxe |
| --- | --- |
| Site | `[GitHub](https://github.com)` |
| Arquivo do projeto | `[Leia mais](../README.md)` |
| Seção desta página | `[Ver listas](#03--listas-e-tarefas)` |
| Imagem | `![Fluxo de branches](../img/gitflow.png)` |
| Imagem clicável | `[![Fluxo de branches](../img/gitflow.png)](../README.md)` |

## 03 · Listas e tarefas

```markdown
1. Criar uma branch
2. Abrir um PR
   - Descrever a mudança
   - Pedir revisão

- [x] Rodar testes
- [ ] Fazer merge
```

1. Criar uma branch
2. Abrir um PR
   - Descrever a mudança
   - Pedir revisão

- [x] Rodar testes
- [ ] Fazer merge

## 04 · Tabelas e citações

```markdown
| Branch | Status | Commits |
| :--- | :---: | ---: |
| main | Estável | 12 |
| docs | Em revisão | 3 |
```

| Branch | Status | Commits |
| :--- | :---: | ---: |
| main | Estável | 12 |
| docs | Em revisão | 3 |

**Alinhamento** — `:---` à esquerda, `:---:` ao centro e `---:` à direita.

`> Qual branch devo usar?`

> Qual branch devo usar?

## 05 · Blocos de código

**Três crases** delimitam o bloco. A linguagem define o destaque de sintaxe.

````markdown
```javascript
const soma = 1 + 2;
```
````

```javascript
const soma = 1 + 2;
```

**Outras linguagens** — `bash` para terminal, `python` para Python e `sql` para consultas.

## 06 · Atalhos do GitHub

| Em issues e PRs | Exemplo de uso |
| --- | --- |
| `@usuario` | Mencionar alguém |
| `#42` | Referenciar uma issue ou PR |
| `/code` | Inserir um bloco de código |
| `/table` | Escolher linhas e colunas |
| `/tasklist` | Criar tarefas na descrição de uma issue |
| `/saved-replies` | Inserir uma resposta salva |
| `/template` | Usar um modelo do repositório |
