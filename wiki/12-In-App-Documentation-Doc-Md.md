# 12. In-App Documentation (`doc.md`)

The `doc.md` file provides the built-in, native markdown documentation rendered when users view documentation in the NEXUS **Documentos & Guias** tab or run help commands.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](12-Documentacao-Interna-Doc-Md.pt-BR.md)
- 🇪🇸 [**Español (es)**](12-Documentacion-Interna-Doc-Md.es.md)

---

## 📝 1. Recommended Structure for `doc.md`

```markdown
# 🧩 My Plugin

Comprehensive in-app guide and reference manual for My Plugin on NEXUS.

---

## 📌 Overview

Brief summary explaining the plugin's capabilities, threat intelligence sources, and operational value.

---

## ✨ Features

- **Automated Artifact Analysis:** Detects malicious IPs and domains.
- **Fast Responses:** Direct query via `/my-plugin` slash command.
- **Cached Results:** Fast responses with 1-hour TTL.

---

## ⚡ Slash Commands (`Fastr`)

| Command | Usage | Description |
|---|---|---|
| `/my-plugin` | `/my-plugin <target>` | Runs an instant intelligence lookup on the specified artifact. |

---

## 🔌 API Endpoints

- `GET /api.php?action=my_plugin_fetch_data&target=example.com`
- `POST /api.php?action=my_plugin_settings_save`

---

## ⚙️ Configuration

1. Obtain your API Key from the official provider.
2. Open **My Plugin → Configurações**.
3. Paste the key and click **Salvar**.
```
