# Autenticação e autorização no GitHub

> **Autenticação** confirma quem você é. **Autorização** define o que você pode fazer. Por exemplo, entrar com a conta corporativa comprova sua identidade. Para enviar código a um repositório privado, você também precisa de permissão de escrita.

## 01 · Como comprovar a identidade

| Recurso | Como funciona |
| --- | --- |
| 2FA | Combina dois fatores, como senha e código temporário de um aplicativo autenticador. |
| GitHub Mobile | Permite aprovar uma solicitação de login pelo celular. |
| Passkey | Usa WebAuthn para entrar com biometria, PIN ou chave de segurança, sem digitar a senha. |
| SAML SSO | Permite usar o login corporativo para acessar recursos protegidos do GitHub. |

O **provedor de identidade (IdP)**, como Microsoft Entra ID ou Okta, autentica o usuário e envia ao GitHub uma confirmação de identidade via SAML.

## 02 · Habilitar e exigir o SSO

**Habilitar** o SSO permite testar a integração e vincular contas pessoais às identidades corporativas. **Exigir** o SSO torna essa autenticação obrigatória para acessar os recursos protegidos.

- **Na organização**, a política vale para uma organização. É útil para testar a implantação. Membros sem identidade vinculada podem perder a associação quando a exigência entra em vigor.
- **Na empresa**, a política abrange todas as organizações. Os membros precisam se autenticar pelo IdP ao voltar a acessar os recursos protegidos.

Antes de exigir o SSO, teste a conexão, avise os membros e confira quem já vinculou a conta.

## 03 · Acesso aos repositórios

A **visibilidade** define o público do repositório. Qualquer pessoa pode consultar um repositório público. Um interno fica visível aos membros da empresa. Um privado exige acesso concedido.

Para trabalhar com dados privados, confira três pontos.

1. **Permissão** — a função recebida diretamente ou por uma equipe determina quais ações o usuário pode executar.
2. **Credencial** — para usar Git via HTTPS ou acessar a API, um token de acesso pessoal (PAT) refinado permite limitar repositórios, permissões e validade. Para Git via SSH, use uma chave SSH.
3. **Política da organização** — com SAML SSO, autorize chaves SSH e PATs clássicos para a organização. Nos PATs refinados, a autorização ocorre durante a criação. Também podem existir restrições por IP ou por aplicativo.

## 04 · SCIM e sincronização de equipes

| Recurso | O que automatiza |
| --- | --- |
| SCIM | Criação, atualização e remoção de acesso de usuários conforme os dados do IdP. |
| Sincronização de equipes | Entrada e saída de membros de uma equipe do GitHub conforme o grupo vinculado no IdP. |
| SCIM de grupos | Gerenciamento de grupos e seus membros pelo IdP em ambientes compatíveis. |

## 05 · Contas gerenciadas e auditoria

Com **Enterprise Managed Users (EMU)**, a empresa controla as contas pelo IdP. A colaboração externa é restrita. Por exemplo, contas gerenciadas não podem enviar código nem criar forks fora da empresa.

Para revisar o acesso, filtre os membros por 2FA na aba **People**, confira as sessões SAML ativas e consulte o **audit log** para identificar alterações de permissões.
