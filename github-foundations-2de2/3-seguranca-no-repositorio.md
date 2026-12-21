# Segurança no repositório

> **Shift left** significa antecipar as verificações de segurança no ciclo de desenvolvimento. Detectar problemas enquanto o código ainda está em revisão reduz o retrabalho.

## 01 · Como relatar vulnerabilidades

A aba **Security** reúne a política de segurança, os avisos e os alertas do repositório.

- **`SECURITY.md`** — informa quais versões recebem correções de segurança e como relatar uma vulnerabilidade em particular.
- **Security Advisories** — permitem que os mantenedores discutam e preparem a correção em privado antes de publicar o aviso.

## 02 · Como evitar a exposição de dados

O **`.gitignore`** indica quais arquivos ainda não rastreados o Git deve ignorar. Cada pasta pode ter seu próprio arquivo com regras específicas.

```gitignore
# Arquivos de ambiente em qualquer pasta
.env

# Pasta config na raiz do repositório
/config/

# Arquivos JavaScript dentro de Web/TypeScript e suas subpastas
/Web/TypeScript/**/*.js
```

> **Atenção** — o `.gitignore` não afeta arquivos já rastreados. Se uma credencial foi publicada, revogue-a ou substitua-a imediatamente. Apagar o arquivo no próximo commit ainda deixa o segredo no histórico.

## 03 · Proteção de branches

As regras de proteção permitem definir o que precisa acontecer antes do merge em uma branch como a `main`.

- **Revisões obrigatórias** — exija aprovações no pull request (PR). É possível invalidar aprovações antigas após novos commits ou exigir que outra pessoa aprove o último push.
- **Verificações obrigatórias** — exija que o build, os testes automatizados e o linter passem antes do merge.

## 04 · Quem revisa cada alteração?

O arquivo **`CODEOWNERS`** define os responsáveis pela revisão de arquivos ou pastas. Ele pode ficar em `.github/`, na raiz ou em `docs/`.

```text
*.js     @js-owner
/build/  @octocat
```

Nesse exemplo, o GitHub solicita a revisão de `@js-owner` para arquivos JavaScript e de `@octocat` para a pasta `build` da raiz. Para tornar a aprovação obrigatória, ative **Require review from Code Owners** na regra de proteção da branch.

## 05 · Segurança automatizada

| Recurso | Para que serve |
| --- | --- |
| **Dependency graph** | Mapeia as dependências do projeto a partir de manifestos e arquivos de bloqueio (lockfiles). |
| **Dependabot alerts** | Avisa quando uma dependência tem uma vulnerabilidade conhecida. |
| **Dependabot security updates** | Abre PRs com atualizações que corrigem vulnerabilidades quando há uma versão compatível disponível. |
| **Code scanning** | Analisa o código em busca de falhas de segurança. O **CodeQL** usa consultas para identificar padrões vulneráveis. |
| **Secret scanning** | Detecta credenciais expostas, como tokens e chaves de API, inclusive no histórico do Git. |
