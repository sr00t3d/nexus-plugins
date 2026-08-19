# 🧩 Wiki do Desenvolvedor de Plugins NEXUS

Bem-vindo à documentação técnica oficial e guia de desenvolvimento para criação, publicação e manutenção de plugins para o **NEXUS Intelligence Platform**.

---

### 🌐 Selecione o Idioma
- 🇬🇧 [**English (en)**](Home.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](Home.es.md)

---

## 📚 Índice Completo de Guias

### 🚀 Publicação & Ecossistema
| Seção | Descrição | Link |
|---|---|---|
| **01. Como Enviar um Plugin** | Passo a passo de envio via Formulários do GitHub e Pull Requests | [Ler Guia →](01-Submeter-Plugin.pt-BR.md) |
| **02. Como Atualizar um Plugin** | Versionamento SemVer, migrações de banco (`update.sql`) e novas releases | [Ler Guia →](02-Atualizar-Plugin.pt-BR.md) |
| **03. Plugins Grátis vs Premium** | Modelos de licenciamento, validação de chaves de API, monetização e conformidade | [Ler Guia →](03-Plugins-Gratis-e-Premium.pt-BR.md) |

### 🛠️ Arquitetura Técnica & Arquivos Principais
| Seção | Descrição | Link |
|---|---|---|
| **04. Guia Técnico de Criação de Plugins** | Visão técnica: `PluginManager`, PHP backend, Alpine.js frontend, SQL e Segurança | [Ler Guia →](04-Guia-Tecnico-Criacao-Plugin.pt-BR.md) |
| **05. Integrando a IA do NEXUS** | Sinais do Intelligence Hub, Subagentes Satélites, Controle de IA, MCP e chat | [Ler Guia →](05-Integrando-IA-NEXUS.pt-BR.md) |
| **06. Respostas Rápidas (`fastr.json`)** | Comandos de terminal (`/cmd`), sugestões de autocompletar e ações rápidas | [Ler Guia →](06-Respostas-Rapidas-Fastr.pt-BR.md) |
| **07. Traduções (`lang.json`)** | Internacionalização multi-idioma (pt_BR, en_US, es_ES) e helper `t()` | [Ler Guia →](07-Internacionalizacao-Lang-Json.pt-BR.md) |
| **08. Manifesto (`plugin.json`)** | Esquema de identidade do plugin: slug, categorias, ícones e permissões | [Ler Guia →](08-Manifesto-Plugin-Json.pt-BR.md) |
| **09. Interface Frontend (`tab.php`)** | Componente Alpine.js, aba obrigatória de Configurações, nonces CSP e toasts | [Ler Guia →](09-Interface-Frontend-Tab-Php.pt-BR.md) |
| **10. Lógica de Backend (`backend.php`)** | Lógica de negócio, consultas seguras no `DB`, cache e histórico de execuções | [Ler Guia →](10-Logica-Backend-Php.pt-BR.md) |
| **11. Ponto de Entrada (`plugin.php`)** | Inicializador: `registerTab`, `registerDoc`, `registerAction` e enrichers | [Ler Guia →](11-Ponto-Entrada-Plugin-Php.pt-BR.md) |
| **12. Documentação Interna (`doc.md`)** | Manual Markdown exibido na aba Documentos & Guias do painel NEXUS | [Ler Guia →](12-Documentacao-Interna-Doc-Md.pt-BR.md) |
| **13. Ícones e Padrões Visuais** | Especificações do SVG vetorial (`icon.svg`), ícones Lucide e cores de destaque | [Ler Guia →](13-Icones-e-Padroes-Visuais.pt-BR.md) |
| **14. Padrão de README do Plugin** | Formato de `README.md` e `README.pt-BR.md` em repositórios individuais | [Ler Guia →](14-Padrao-Readme-Plugin.pt-BR.md) |

### 🔒 Segurança, Banco de Dados & Recursos Avançados
| Seção | Descrição | Link |
|---|---|---|
| **15. Sanitizadores Nativos & Segurança** | Sanitização de dados (`nx_sn_*`), execução segura (`nx_secure_exec_*`) e anti-XSS | [Ler Guia →](15-Sanitizadores-Nativos-e-Seguranca.pt-BR.md) |
| **16. Banco de Dados & Migrações SQL** | Scripts de ciclo de vida (`install.sql`, `update.sql`, `uninstall.sql`) e prefixos de tabela | [Ler Guia →](16-Banco-de-Dados-e-Migracoes-SQL.pt-BR.md) |
| **17. Controle de Acesso & Permissões** | Controle RBAC, proteção de endpoints administrativos e permissões de perfil | [Ler Guia →](17-Controle-de-Acesso-e-Permissoes.pt-BR.md) |
| **18. Tarefas Agendadas & Cronjobs** | Registro de rotinas de segundo plano, integração com workers e despacho assíncrono | [Ler Guia →](18-Tarefas-Agendadas-e-Cronjobs.pt-BR.md) |
