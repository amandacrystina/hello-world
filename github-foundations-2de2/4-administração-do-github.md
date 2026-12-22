# Administração do GitHub

> O princípio do **menor privilégio** orienta a concessão de acesso. Dê a cada pessoa apenas as permissões necessárias para realizar seu trabalho e revise essas permissões quando a função mudar.

## 01 · Níveis de administração

| Nível | Quem administra | Responsabilidades |
| --- | --- | --- |
| Empresa | Enterprise owner | Define políticas comuns, gerencia organizações e cobrança. |
| Organização | Organization owner | Gerencia membros, equipes, repositórios, segurança e permissões básicas. |
| Equipe | Team maintainer | Gerencia membros, revisões de código e lembretes de pull requests. |
| Repositório | Admin | Configura acessos, regras e integrações do projeto. |

Uma organização única facilita a colaboração e a manutenção. Várias organizações ajudam a separar unidades com necessidades distintas, mas exigem mais coordenação. As políticas da empresa limitam as opções disponíveis em cada organização.

## 02 · Autenticação

**Autenticação** confirma quem você é. **Autorização** determina o que você pode fazer.

- **Navegador** — a autenticação de dois fatores (2FA) acrescenta uma segunda verificação ao login com senha.
- **Token de acesso pessoal (PAT)** — permite autenticar operações Git via HTTPS e chamadas à API. Limite o escopo e defina uma validade.
- **Chave SSH** — autentica operações Git por meio de um par de chaves.
- **Deploy key** — dá a um servidor acesso a um repositório específico, com leitura por padrão.
- **SAML SSO** — centraliza o login em um provedor de identidade. O GitHub Enterprise Server também oferece integração com LDAP.

## 03 · Permissões de repositório

| Função | O que permite |
| --- | --- |
| Read | Consultar e clonar o código. |
| Triage | Organizar issues e pull requests sem gravar código. |
| Write | Enviar alterações e fazer merge conforme as regras da branch. |
| Maintain | Gerenciar o projeto e parte das configurações. |
| Admin | Gerenciar o acesso e executar ações sensíveis, como excluir o repositório. |

O acesso pode vir da permissão básica da organização, de uma equipe ou de um convite direto. Em geral, prevalece a permissão mais alta concedida. Equipes filhas herdam o acesso das equipes pai.

**Exemplo** — quem recebe Read diretamente e Write por uma equipe mantém Write enquanto fizer parte dela. Para reduzir esse acesso, revise também as equipes.

## 04 · Forks e colaboração

Um **fork** é uma cópia vinculada ao repositório de origem. Quem tem apenas leitura pode trabalhar no próprio fork e propor mudanças por pull request, quando a política permite criar forks.

Repositórios públicos permitem forks. Em privados e internos, confira as políticas da empresa, da organização e do repositório.

## 05 · Monitoramento e auditoria

- **Insights** mostra a atividade do projeto, como frequência de commits e contribuições.
- **Settings → Manage access** mostra quem tem acesso e com qual função.
- **Audit log** ajuda a identificar quem alterou permissões, quando e em qual recurso.

## 06 · Controle de acesso em escala

Prefira leitura como padrão quando todos precisarem consultar o código. Conceda escrita às equipes responsáveis. Para projetos restritos, remova o acesso básico e conceda permissões explicitamente.

- Sincronize equipes com grupos do Active Directory para acompanhar entradas, transferências e saídas.
- Use a API para revisar permissões em várias organizações e localizar acessos desnecessários.
- Aplique **rulesets** para exigir revisões e verificações antes do merge. Restrinja as exceções (**bypass**) a quem precisa delas e audite seu uso.
