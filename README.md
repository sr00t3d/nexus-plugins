# 🧩 NEXUS Plugins Central Repository

[![NEXUS Platform](https://img.shields.io/badge/NEXUS-Platform-0052cc.svg)](https://github.com/sr00t3d/nexus)
[![Plugin Standard](https://img.shields.io/badge/Plugin%20Standard-v4.2-emerald.svg)](https://github.com/sr00t3d/nexus)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Official central distribution repository and marketplace for **NEXUS Intelligence Platform** plugins.

This repository serves as the official registry for compiled, self-contained plugin ZIP packages. NEXUS instances worldwide query this repository to enable one-click plugin discovery, remote installations, automated update checks, and seamless upgrades from the Admin Dashboard.

---

## 🏛️ Repository Architecture

To maintain simplicity, clean distribution, and security, **this repository only hosts compiled release ZIP archives**:

```
nexus-plugins/
├── {plugin-slug}.zip     # Self-contained compiled plugin package (contains all plugin files, metadata & icons)
└── README.md             # Repository documentation and publishing guidelines
```

> **Everything is embedded:** Metadata (`plugin.json`), icons (`icon.svg`), logic (`plugin.php`, `backend.php`), frontend views (`tab.php`), and localization (`lang.json`) are all packaged inside the single `{plugin-slug}.zip` file. NEXUS automatically inspects the archive upon discovery.

---

## 📦 Anatomy of a NEXUS Plugin (Inside the ZIP)

Every plugin submitted as `{slug}.zip` must contain a valid root folder or standard structure with the following files:

```
{plugin-slug}.zip
└── {plugin-slug}/
    ├── plugin.json         # [Required] Plugin manifest & metadata (name, slug, version, description, author, website)
    ├── plugin.php          # [Required] Entry point (registers tab, docs, API actions, and enrichers)
    ├── backend.php         # [Required] Backend business logic, API calls, and DB methods
    ├── tab.php             # [Required] Alpine.js frontend view with mandatory Settings tab
    ├── lang.json           # [Required] Multi-language dictionary (pt_BR and en_US)
    ├── doc.md              # [Required] In-app markdown documentation
    ├── fastr.json          # [Required] Fastr terminal slash command definitions
    ├── icon.svg            # [Required] Vector SVG icon
    ├── README.md           # [Required] English technical documentation
    ├── README.pt-BR.md     # [Required] Portuguese technical documentation
    ├── install.sql         # [Optional] Initial database schema (CREATE TABLE IF NOT EXISTS)
    ├── update.sql          # [Optional] Incremental migration schema (ALTER TABLE, CREATE INDEX)
    └── uninstall.sql       # [Optional] Database cleanup queries on removal
```

### Plugin Manifest Schema (`plugin.json`)

```json
{
  "name": "Cloudflare Turnstile",
  "slug": "cloudflare-turnstile",
  "version": "1.1.0",
  "description": "Smart CAPTCHA-free bot protection and interactive Turnstile verification widget.",
  "author": "NEXUS Core Team",
  "author_url": "https://github.com/sr00t3d",
  "website": "https://developers.cloudflare.com/turnstile/",
  "category": "Security",
  "icon": "icon.svg",
  "is_core": false
}
```

---

## 🛡️ Mandatory Development & Security Rules

All plugins submitted to this repository undergo automated and manual security review. Violations will result in rejection.

### 1. ❌ Absolute Ban on Mock / Fake Data
- **NEVER** return hardcoded fake arrays, simulated demo charts, or mock data when credentials are missing.
- When an API key or service is unconfigured, API actions must return:
  ```json
  {
    "ok": false,
    "error": "API Key não configurada. Configure nas Configurações do plugin.",
    "http_code": 401
  }
  ```
- Intelligence Hub enrichers must immediately return `[]` if no API key is present (`if ($apiKey === '') return [];`).

### 2. ⚙️ Mandatory "Settings" Tab in Frontend
Every plugin that requires external credentials or configuration must feature a dedicated **Settings / Configurações** sub-tab in `tab.php`:
1. **Instructions Box:** Step-by-step instructions with direct links to the provider developer console and plan requirements.
2. **Password Inputs:** Key/token fields with `type="password" autocomplete="off"`.
3. **Save Action:** Saves via `{plugin}_settings_save` with inline success/error feedback.
4. **Header Status Badge:** Interactive indicator showing connection status and linking directly to Settings when unconfigured.

### 3. 🔒 Sanitization, DB Security & Execution
- **Input Sanitization:** Sanitize all incoming parameters with `nx_sn_*()` helpers (`nx_sn_string`, `nx_sn_int`, `nx_sn_email`, etc.).
- **Prepared Statements:** All database queries must use `DB::fetch()`, `DB::fetchAll()`, `DB::insert()`, `DB::update()`, or PDO prepared statements. Dynamic string concatenation in SQL is strictly forbidden.
- **System Command Execution:** Shell commands must exclusively use `nx_secure_exec_*()` helpers. Direct `shell_exec()`, `exec()`, `passthru()`, or `system()` calls are prohibited.
- **CSP Nonce:** All `<script>` tags in `tab.php` must include the nonce attribute:
  ```php
  <script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
  ```
- **Secret Masking:** API keys and tokens must always be masked (`••••••••`) before returning to the frontend or writing to logs.

---

## 🚀 How to Develop & Submit a Plugin

```
┌─────────────────────────┐          ┌───────────────────────────┐          ┌─────────────────────────┐
│ Standalone Source Repo  │          │   Local NEXUS Workspace   │          │  sr00t3d/nexus-plugins  │
│ (e.g. github.com/user/  │ ───────► │ (Build, Test & Package    │ ───────► │  (Pull Request with     │
│  nexus-my-plugin)       │          │  Clean ZIP Archive)       │          │   Compiled ZIP Package) │
└─────────────────────────┘          └───────────────────────────┘          └─────────────────────────┘
```

### Step 1: Develop in a Separate Repository
Maintain your plugin source code in an independent Git repository (e.g. `https://github.com/your-username/nexus-my-plugin`). This keeps your Git history, CI/CD, and issue tracking isolated and clean.

### Step 2: Build & Package the ZIP
Package your plugin directory into a clean self-contained archive without development artifacts:

```bash
# Navigate to your plugin folder
cd plugins/my-plugin

# Ensure no temporary or OS files exist
find . -name ".DS_Store" -delete
find . -name "__MACOSX" -delete

# Create the compiled ZIP package
cd ..
zip -r my-plugin.zip my-plugin/ -x "*.git*" "*.github*" "*node_modules*" "*.DS_Store*" "*tests*"
```

### Step 3: Fork and Submit to `nexus-plugins`
1. Fork `https://github.com/sr00t3d/nexus-plugins`.
2. Place `my-plugin.zip` in the repository root.
3. Commit your changes:
   ```bash
   git commit -m "feat(plugin): add my-plugin v1.0.0"
   ```
4. Open a Pull Request against `sr00t3d/nexus-plugins:main`.
5. In the PR description, link your source repository, changelog, and testing instructions.

---

## 🔍 Review & Approval Lifecycle

```
[PR Submitted] ──► [Automated Scan (Semgrep & Lint)] ──► [Manual Security Audit] ──► [Merged to Main] ──► [Live in Dashboard]
```

1. **Automated Validation:**
   - Inspection and schema validation of `plugin.json` inside the ZIP archive.
   - Structural scan checking for mandatory files (`tab.php`, `lang.json`, `doc.md`, `icon.svg`).
   - SQL safety verification (`plugin_admin_sql_is_safe`).
2. **Manual Security Review:**
   - Verification of input sanitization and absence of mock data.
   - Code audit for external connection security and credential protection.
   - UI/UX compliance with Alpine.js + Tailwind CSS and NEXUS design patterns.
3. **Release & Availability:**
   - Once merged, all NEXUS installations automatically see the plugin in **Admin → Gestão de Plugins → Instalar Novo Plugin → Instalar da Central**.

---

## 🔄 Versioning & Automatic Updates

NEXUS uses **Semantic Versioning (SemVer)** (`MAJOR.MINOR.PATCH`):
- `1.0.0` $\rightarrow$ Initial release.
- `1.0.1` $\rightarrow$ Bug fixes / patch updates.
- `1.1.0` $\rightarrow$ New features, additional API endpoints, or enhanced views.
- `2.0.0` $\rightarrow$ Major architecture revisions.

When publishing an update:
1. Update `version` in `plugin.json` inside your plugin repository.
2. Provide `update.sql` / `update.php` if database schema or configuration migrations are required.
3. Submit a PR with the updated `{slug}.zip`.
4. NEXUS dashboards automatically compare the installed version with the remote archive (`compareVersions()`), highlighting the amber **"Atualização / Update"** badge and enabling one-click updates.

---

## 📄 License

Plugins published in this repository must adopt open-source licensing (MIT, Apache-2.0, or BSD-3-Clause). See individual plugin manifests for third-party service terms and licenses.
