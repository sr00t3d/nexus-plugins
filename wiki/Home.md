# 🧩 NEXUS Plugins Developer Wiki

Welcome to the official developer documentation and technical guide for building, publishing, and maintaining plugins for the **NEXUS Intelligence Platform**.

---

### 🌐 Select Language / Selecione o Idioma / Seleccione el Idioma
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](Home.pt-BR.md)
- 🇪🇸 [**Español (es)**](Home.es.md)

---

## 📚 Complete Table of Contents

### 🚀 Publishing & Ecosystem
| Section | Description | Link |
|---|---|---|
| **01. How to Submit a Plugin** | Step-by-step submission guide using GitHub Issue Forms and Pull Requests | [Read Guide →](01-Submitting-a-Plugin.md) |
| **02. How to Update a Plugin** | Version bumping (SemVer), database migrations, and release packaging | [Read Guide →](02-Updating-a-Plugin.md) |
| **03. Free vs Premium Plugins** | Licensing models, API key management, monetization, and compliance | [Read Guide →](03-Free-vs-Premium-Plugins.md) |

### 🛠️ Technical Architecture & Core Files
| Section | Description | Link |
|---|---|---|
| **04. Technical Creation Guide** | Deep overview: `PluginManager`, PHP backend, Alpine.js frontend, SQL, and Security | [Read Guide →](04-Technical-Plugin-Creation-Guide.md) |
| **05. Integrating NEXUS AI** | Intelligence Hub signals, Satellite Subagents, IA Control, MCP, and chat events | [Read Guide →](05-Integrating-NEXUS-AI.md) |
| **06. Fast Responses (`fastr.json`)** | Terminal slash commands (`/cmd`), autocomplete suggestions, and quick actions | [Read Guide →](06-Fastr-Slash-Commands.md) |
| **07. Translations (`lang.json`)** | Multi-language internationalization (pt_BR, en_US, es_ES) and `t()` helpers | [Read Guide →](07-Internationalization-Lang-Json.md) |
| **08. Manifest (`plugin.json`)** | Identity manifest schema: slug, categories, icons, permissions, and metadata | [Read Guide →](08-Plugin-Manifest-Plugin-Json.md) |
| **09. Frontend (`tab.php`)** | Alpine.js components, mandatory Settings tab layout, CSP nonces, and toasts | [Read Guide →](09-Frontend-Tab-Php.md) |
| **10. Backend Logic (`backend.php`)** | Modular business logic, PDO `DB` queries, caching layers, and history logging | [Read Guide →](10-Backend-Php-Logic.md) |
| **11. Entry Point (`plugin.php`)** | Master bootstrapper: `registerTab`, `registerDoc`, `registerAction`, and enrichers | [Read Guide →](11-Plugin-Php-Entry-Point.md) |
| **12. In-App Docs (`doc.md`)** | Markdown technical manual rendered in the NEXUS Documents & Guides tab | [Read Guide →](12-In-App-Documentation-Doc-Md.md) |
| **13. Icons & Visual Standards** | Vector SVG specifications (`icon.svg`), Lucide fallbacks, and brand badge colors | [Read Guide →](13-Plugin-Icons-And-Visual-Standards.md) |
| **14. Standalone README Standards** | Formatting `README.md` and `README.pt-BR.md` in individual plugin repositories | [Read Guide →](14-Plugin-Readme-Standards.md) |

### 🔒 Security, Database & Advanced Capabilities
| Section | Description | Link |
|---|---|---|
| **15. Native Sanitizers & Helpers** | Input sanitization (`nx_sn_*`), safe process execution (`nx_secure_exec_*`), and XSS prevention | [Read Guide →](15-Native-Sanitizers-And-Security-Helpers.md) |
| **16. Database Schemas & Migrations** | SQL lifecycle scripts (`install.sql`, `update.sql`, `uninstall.sql`), table naming, and constraints | [Read Guide →](16-Database-Schema-And-Lifecycle-Migrations.md) |
| **17. Permissions & Access Control** | Role-Based Access Control (RBAC), admin endpoint protection, and profile capabilities | [Read Guide →](17-Plugin-Permissions-And-Access-Control.md) |
| **18. Scheduled Tasks & Cronjobs** | Registering periodic background cronjobs, worker integration, and async dispatching | [Read Guide →](18-Scheduled-Tasks-And-Cronjobs.md) |
