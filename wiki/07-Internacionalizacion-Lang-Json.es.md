# 07. Multi-Idioma y Traducciones (`lang.json`)

NEXUS cuenta con soporte nativo para internacionalización (i18n). Cada plugin debe incluir un archivo `lang.json` con soporte para **Español (`es_ES`)**, **Portugués (`pt_BR`)** e **Inglés (`en_US`)**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](07-Internationalization-Lang-Json.md)
- 🇧🇷 [**Português (pt-BR)**](07-Internacionalizacao-Lang-Json.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 📋 1. Esquema de `lang.json`

```json
{
  "es_ES": {
    "header": {
      "title": "Cloudflare Turnstile",
      "subtitle": "Protección inteligente contra bots sin CAPTCHA"
    },
    "tabs": {
      "dashboard": "Panel",
      "config": "Configuración"
    }
  }
}
```
