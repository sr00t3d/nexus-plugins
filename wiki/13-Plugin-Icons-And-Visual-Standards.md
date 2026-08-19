# 13. Plugin Icons & Visual Standards (`icon.svg`)

NEXUS uses modern, clean, vector iconography across its sidebar, marketplace, widgets, and modals.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](13-Icones-e-Padroes-Visuais.pt-BR.md)
- 🇪🇸 [**Español (es)**](13-Iconos-y-Estandares-Visuales.es.md)

---

## 🎨 1. Supported Icon Formats

| Format | Specification | Use Case |
|---|---|---|
| **Vector SVG (`icon.svg`)** | **Preferred.** Scalable vector graphics (`viewBox="0 0 24 24"`). | Custom branding, company logos, unique security tools. |
| **Lucide Icon Name (`icon_lucide`)** | Built-in Lucide icon library (e.g. `shield`, `terminal`, `cpu`, `activity`, `database`). | Fast integration for common utilities. |

---

## 📐 2. SVG Specifications for `icon.svg`

To ensure crisp rendering in both Light and Dark themes, follow these parameters:
* **ViewBox:** `0 0 24 24`
* **Stroke Width:** `2` (or `1.75`)
* **Stroke Linecap / Linejoin:** `round`
* **Colors:** Use `currentColor` for line strokes so the icon automatically adapts to theme colors, or inline curated hex colors for branded logos.

### Example `icon.svg`
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
  <path d="m9 12 2 2 4-4"/>
</svg>
```

---

## 🎨 3. Background Color Badge (`icon_bg`)

In `plugin.json`, specify an optional `icon_bg` hex color matching your brand:
```json
{
  "icon": "icon.svg",
  "icon_bg": "#0052cc"
}
```
In the NEXUS UI, this creates a polished, rounded icon container with smooth background tinting (`rounded-2xl`).
