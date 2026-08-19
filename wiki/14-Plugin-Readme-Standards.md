# 14. Standalone Plugin README Standards (`README.md` & `README.pt-BR.md`)

When maintaining your plugin in a standalone Git repository (e.g. `github.com/user/nexus-my-plugin`), you must provide a comprehensive, beautifully structured **English `README.md`** and **Portuguese `README.pt-BR.md`**.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](14-Padrao-Readme-Plugin.pt-BR.md)
- 🇪🇸 [**Español (es)**](14-Estandar-Readme-Plugin.es.md)

---

## 📋 1. Standard Template Structure

```markdown
# 🧩 Plugin Name — NEXUS Extension

[![NEXUS Platform](https://img.shields.io/badge/NEXUS-Platform-0052cc.svg)](https://github.com/sr00t3d/nexus)
[![Plugin Version](https://img.shields.io/badge/version-1.1.0-emerald.svg)](plugin.json)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Short, punchy summary of what this plugin accomplishes for the NEXUS platform.

---

## ✨ Key Features

- **Real-Time Threat Detection:** Scans targets against external threat intelligence databases.
- **Fast Responses:** Integrated `/my-plugin` slash command.
- **Zero Mock Policy:** True data enrichment with native fallback handling.
- **Multi-Language:** Fully translated into Portuguese (`pt_BR`) and English (`en_US`).

---

## 🚀 Installation

### Option 1: 1-Click Install via NEXUS Central (Recommended)
1. Open your NEXUS panel and navigate to **Admin → Gestão de Plugins → Instalar Novo Plugin → Instalar da Central**.
2. Search for **Plugin Name** and click **Instalar**.

### Option 2: Manual ZIP Upload
1. Download the latest release package from the [Releases](https://github.com/user/nexus-my-plugin/releases) tab.
2. Navigate to **Admin → Gestão de Plugins → Enviar Pacote (.ZIP)** and upload the file.

---

## ⚙️ Configuration & API Keys

1. Navigate to **Plugin Name → Configurações**.
2. Follow the onboarding instructions to generate your API token from the provider console.
3. Paste your API Key in the secure password input and click **Salvar**.

---

## ⚡ Slash Commands (`Fastr`)

| Command | Syntax | Description |
|---|---|---|
| `/my-plugin` | `/my-plugin <target>` | Runs an instant query on the target artifact. |

---

## 🛡️ Security & Privacy Compliance

- ✅ No mock data or fake simulation arrays.
- ✅ All input parameters sanitized using `nx_sn_*()` helpers.
- ✅ Strict PDO prepared statements for database operations.
- ✅ Command execution guarded by `nx_secure_exec_*()`.
- ✅ Secret masking for logs and client responses.

---

## 📄 License

Distributed under the [MIT License](LICENSE).
```
