# 08. Plugin Manifest (`plugin.json`)

The `plugin.json` file is the official identity card and metadata manifest of any NEXUS plugin. It is read during discovery, catalog compilation, permission management, and tab generation.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](08-Manifesto-Plugin-Json.pt-BR.md)
- 🇪🇸 [**Español (es)**](08-Manifiesto-Plugin-Json.es.md)

---

## 📋 1. Complete Manifest Schema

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
  "icon_lucide": "shield-check",
  "icon_bg": "#f97316",
  "is_core": false,
  "protected": false,
  "legacy_slugs": ["cf-turnstile"]
}
```

---

## 🔑 2. Field Specifications

| Field | Type | Required? | Description |
|---|---|---|---|
| `name` | `string` | **Yes** | Display title shown across NEXUS dashboard and catalogs (e.g. `Cloudflare Turnstile`). |
| `slug` | `string` | **Yes** | Unique system identifier. Lowercase letters, numbers, and hyphens only (`^[a-z0-9-]+$`). Must match folder and ZIP name. |
| `version` | `string` | **Yes** | Semantic version string (`MAJOR.MINOR.PATCH`, e.g. `1.1.0`). |
| `description` | `string` | **Yes** | Comprehensive description (1–2 sentences) explaining the plugin's purpose. |
| `author` | `string` | **Yes** | Developer or organization name (e.g. `Percio Andrade`). |
| `author_url` | `string` | No | Link to developer GitHub profile or personal website. |
| `website` | `string` | No | Link to official documentation or third-party service provider. |
| `category` | `string` | **Yes** | Category identifier used for UI filtering. |
| `icon` | `string` | No | Relative path to local vector icon (typically `icon.svg`). |
| `icon_lucide` | `string` | No | Lucide icon name fallback (e.g. `shield`, `terminal`, `cpu`, `activity`). |
| `icon_bg` | `string` | No | Hex color code used for icon badges and cards (e.g. `#0052cc`, `#f97316`). |
| `is_core` | `boolean` | No | Defaults to `false`. Reserved for official built-in core modules. |
| `protected` | `boolean` | No | Defaults to `false`. If `true`, prevents accidental uninstallation from UI. |
| `legacy_slugs` | `array` | No | Array of previous aliases or older slugs to ensure seamless migration. |

---

## 🏷️ 3. Standard Categories

Select the category that best matches your plugin:
- **`Security`** — Antivirus, WAF, firewalls, and hardening tools.
- **`Threat Intelligence`** — IOC enrichment, malware analysis, reputation APIs (AlienVault OTX, VirusTotal, Kaspesky TIP).
- **`OSINT`** — Reconnaissance, domain search, WHOIS, IP lookup, data leaks.
- **`SIEM`** — Log monitoring, alert triage, incident response, SOC tools.
- **`Red Team & Pentest`** — Port scanning, vulnerability scanning, abuse labs.
- **`AI & Automation`** — LLM models, satellite runners, prompts, automation bots.
- **`Utilities`** — Backups, Turnstile, currency conversion, calculators.
- **`DevOps & Cloud`** — Docker APIs, Kubernetes, OCI, cloud management.
