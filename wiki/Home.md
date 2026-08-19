# 🧩 NEXUS Plugins Developer Wiki

Welcome to the official developer documentation and technical guide for building, publishing, and maintaining plugins for the **NEXUS Intelligence Platform**.

---

### 🌐 Select Language / Selecione o Idioma / Seleccione el Idioma
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](Home.pt-BR.md)
- 🇪🇸 [**Español (es)**](Home.es.md)

---

## 📚 Table of Contents

| Section | Description | Link |
|---|---|---|
| **01. How to Submit a Plugin** | Step-by-step submission guide using GitHub Issue Forms and Pull Requests | [Read Guide →](01-Submitting-a-Plugin.md) |
| **02. How to Update a Plugin** | Version bumping (SemVer), database migrations, and release packaging | [Read Guide →](02-Updating-a-Plugin.md) |
| **03. Free vs Premium Plugins** | Licensing models, API key management, monetization, and compliance | [Read Guide →](03-Free-vs-Premium-Plugins.md) |
| **04. Technical Plugin Creation** | Deep technical anatomy: `PluginManager`, PHP backend, Alpine.js frontend, SQL, and Security | [Read Guide →](04-Technical-Plugin-Creation-Guide.md) |
| **05. Integrating NEXUS AI** | Intelligence Hub signals, Satellite Subagents, IA Control, MCP, and chat events | [Read Guide →](05-Integrating-NEXUS-AI.md) |

---

## 🚀 Quick Start for Developers

NEXUS plugins are modular, self-contained packages. A developer maintains their plugin source code in an independent repository (e.g. `github.com/user/nexus-my-plugin`) and publishes compiled, versioned archives (`{slug}-{version}.zip`) to the central registry.

```
┌─────────────────────────┐          ┌───────────────────────────┐          ┌─────────────────────────┐
│ Standalone Source Repo  │          │   Local NEXUS Workspace   │          │  sr00t3d/nexus-plugins  │
│ (e.g. github.com/user/  │ ───────► │ (Build, Test & Package    │ ───────► │  (Pull Request with     │
│  nexus-my-plugin)       │          │  Clean ZIP Archive)       │          │   {slug}-{version}.zip) │
└─────────────────────────┘          └───────────────────────────┘          └─────────────────────────┘
```

### Key Architectural Tenets
1. **Zero Mock / Fake Data:** If credentials or API keys are unconfigured, return HTTP 401 with an informative message.
2. **Dedicated Settings Tab:** Provide clear onboarding and configuration directly inside the plugin view.
3. **Strict Security:** Sanitize with `nx_sn_*()`, execute shell commands with `nx_secure_exec_*()`, and use PDO prepared statements.
4. **SemVer Multi-Versioning:** Package releases as `{slug}-{version}.zip` to retain historical archives.
