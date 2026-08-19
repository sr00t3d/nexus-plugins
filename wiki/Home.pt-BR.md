# 🧩 Wiki do Desenvolvedor de Plugins NEXUS

Bem-vindo à documentação técnica oficial e guia de desenvolvimento para criação, publicação e manutenção de plugins para o **NEXUS Intelligence Platform**.

---

### 🌐 Selecione o Idioma
- 🇬🇧 [**English (en)**](Home.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](Home.es.md)

---

## 📚 Índice de Conteúdo

| Seção | Descrição | Link |
|---|---|---|
| **01. Como Enviar um Plugin** | Passo a passo de envio via Formulários do GitHub e Pull Requests | [Ler Guia →](01-Submeter-Plugin.pt-BR.md) |
| **02. Como Atualizar um Plugin** | Versionamento SemVer, migrações de banco (`update.sql`) e novas releases | [Ler Guia →](02-Atualizar-Plugin.pt-BR.md) |
| **03. Plugins Grátis vs Premium** | Modelos de licenciamento, validação de chaves de API, monetização e conformidade | [Ler Guia →](03-Plugins-Gratis-e-Premium.pt-BR.md) |
| **04. Guia Técnico de Criação de Plugins** | Anatomia técnica completa: `PluginManager`, PHP backend, Alpine.js frontend, SQL e Segurança | [Ler Guia →](04-Guia-Tecnico-Criacao-Plugin.pt-BR.md) |
| **05. Integrando a IA do NEXUS** | Sinais do Intelligence Hub, Subagentes Satélites, Controle de IA, MCP e chat | [Ler Guia →](05-Integrando-IA-NEXUS.pt-BR.md) |

---

## 🚀 Início Rápido para Desenvolvedores

Os plugins do NEXUS são pacotes modulares e autocontidos. O desenvolvedor mantém o código-fonte em um repositório Git independente (ex: `github.com/usuario/nexus-meu-plugin`) e publica os pacotes compilados e versionados (`{slug}-{versao}.zip`) no registro central.

```
┌─────────────────────────┐          ┌───────────────────────────┐          ┌─────────────────────────┐
│ Repositório Separado    │          │   Workspace Local NEXUS   │          │  sr00t3d/nexus-plugins  │
│ (ex: github.com/user/   │ ───────► │ (Build, Teste & Empacotar │ ───────► │  (Pull Request com o    │
│  nexus-meu-plugin)      │          │  Arquivo ZIP Limpo)       │          │   {slug}-{versao}.zip)  │
└─────────────────────────┘          └───────────────────────────┘          └─────────────────────────┘
```

### Regras Principais de Arquitetura
1. **Zero Dados Mockados/Falsos:** Se credenciais não estiverem configuradas, retorne HTTP 401 com mensagem explicativa.
2. **Aba Configurações Dedicada:** Instruções claras e campos de senha para inserção de credenciais.
3. **Segurança Rigorosa:** Sanitização com `nx_sn_*()`, comandos via `nx_secure_exec_*()` e PDO com prepared statements.
4. **Multi-Versões SemVer:** Nomenclatura no formato `{slug}-{versao}.zip` preservando releases anteriores.
