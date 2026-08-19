# 01. How to Submit a Plugin to NEXUS

This guide walks you through developing, packaging, and publishing a new plugin to the official **NEXUS Central Plugins Registry**.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](01-Submeter-Plugin.pt-BR.md)
- 🇪🇸 [**Español (es)**](01-Enviar-Plugin.es.md)

---

## 🛠️ Step 1: Develop in an Independent Repository

Never submit raw source repositories directly. Instead, maintain your source code in a standalone repository (e.g. `https://github.com/your-username/nexus-my-plugin`).

Inside your local NEXUS installation, develop your plugin in:
```
plugins/{plugin-slug}/
├── plugin.json         # Manifest & metadata
├── plugin.php          # Hooks & entry point
├── backend.php         # Business logic
├── tab.php             # Alpine.js view
├── lang.json           # pt_BR and en_US dictionaries
├── doc.md              # Documentation
├── fastr.json          # Terminal slash commands
├── icon.svg            # Vector icon
└── install.sql         # Initial database schema (if needed)
```

---

## 📦 Step 2: Build the Compiled ZIP Package

Package your plugin into a clean, versioned archive. The archive must follow the naming standard `{slug}-{version}.zip`:

```bash
# Navigate to your plugin folder
cd plugins/my-plugin

# Remove OS artifacts and hidden development files
find . -name ".DS_Store" -delete
find . -name "__MACOSX" -delete

# Create the compiled release ZIP
cd ..
zip -r my-plugin-1.0.0.zip my-plugin/ -x "*.git*" "*.github*" "*node_modules*" "*.DS_Store*" "*tests*"
```

---

## 🚀 Step 3: Submission Options

You can submit your plugin to the official central registry using either of two methods:

### Option A: Interactive GitHub Issue Form (Recommended)
1. Navigate to [**Issues → New Issue → 🧩 Submeter Novo Plugin**](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml).
2. Fill in the interactive form fields:
   * **Plugin Name & Slug** (e.g., `Cloudflare Turnstile` / `cloudflare-turnstile`)
   * **Initial Version** (e.g., `1.0.0`)
   * **Category** (e.g., `Security`, `OSINT`, `SIEM`, `Utilities`)
   * **Source Repository Link**
   * **Security Checklist Confirmation**
3. Submit the issue. Our team will review the code and prepare the integration PR.

### Option B: Direct Pull Request
1. Fork [**github.com/sr00t3d/nexus-plugins**](https://github.com/sr00t3d/nexus-plugins).
2. Place your compiled `my-plugin-1.0.0.zip` file directly in the repository root.
3. Commit your changes:
   ```bash
   git commit -m "feat(plugin): add my-plugin-1.0.0.zip"
   ```
4. Open a Pull Request against `sr00t3d/nexus-plugins:main`.
5. Complete the pre-populated PR checklist.

---

## 🔍 Review & Approval Lifecycle

1. **Automated CI Validation:** The CI runs `scripts/build_catalog.py` to inspect `plugin.json` inside the archive, verifies required files, and checks SQL syntax safety.
2. **Security Audit:** Maintainers review the code to ensure:
   * No mock/fake data is returned.
   * Credentials are saved via `type="password"`.
   * Queries use PDO prepared statements.
   * Shell executions use `nx_secure_exec_*()`.
3. **Merge & Live Release:** Once merged, the GitHub Action automatically updates `catalog.json`. The plugin is immediately available for one-click installation across all NEXUS instances worldwide!
