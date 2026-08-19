# 07. Multi-Language Translations (`lang.json`)

NEXUS natively supports seamless internationalization (i18n). Plugins must ship with a multi-language dictionary `lang.json` containing at least **Portuguese (`pt_BR`)** and **English (`en_US`)**, with optional **Spanish (`es_ES`)**.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](07-Internacionalizacao-Lang-Json.pt-BR.md)
- 🇪🇸 [**Español (es)**](07-Internacionalizacion-Lang-Json.es.md)

---

## 📋 1. `lang.json` Schema

Place `lang.json` in the root of your plugin directory:

```json
{
  "pt_BR": {
    "header": {
      "title": "Cloudflare Turnstile",
      "subtitle": "Proteção inteligente contra bots sem CAPTCHA"
    },
    "tabs": {
      "dashboard": "Painel",
      "config": "Configurações"
    },
    "config": {
      "title": "Configurações da API",
      "site_key": "Site Key",
      "secret_key": "Secret Key",
      "save": "Salvar Configuração",
      "saved_success": "Configurações salvas com sucesso!",
      "missing_keys": "Preencha todas as chaves obrigatórias."
    }
  },
  "en_US": {
    "header": {
      "title": "Cloudflare Turnstile",
      "subtitle": "Smart CAPTCHA-free bot protection"
    },
    "tabs": {
      "dashboard": "Dashboard",
      "config": "Settings"
    },
    "config": {
      "title": "API Configuration",
      "site_key": "Site Key",
      "secret_key": "Secret Key",
      "save": "Save Settings",
      "saved_success": "Settings saved successfully!",
      "missing_keys": "Please enter all required keys."
    }
  },
  "es_ES": {
    "header": {
      "title": "Cloudflare Turnstile",
      "subtitle": "Protección inteligente contra bots sin CAPTCHA"
    },
    "tabs": {
      "dashboard": "Panel",
      "config": "Configuración"
    },
    "config": {
      "title": "Configuración de la API",
      "site_key": "Site Key",
      "secret_key": "Secret Key",
      "save": "Guardar Configuración",
      "saved_success": "¡Configuración guardada con éxito!",
      "missing_keys": "Por favor complete todas las claves requeridas."
    }
  }
}
```

---

## 🎨 2. Registering and Using Translations in `tab.php`

### Step 1: Register the Dictionary
In `tab.php`, register your plugin's dictionary at the top of the file:

```php
<script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
if (window.nexusRegisterPluginI18n) {
    window.nexusRegisterPluginI18n('cloudflare-turnstile', <?= json_encode(function_exists('nx_load_dictionary') ? nx_load_dictionary('cloudflare-turnstile') : (json_decode((string)@file_get_contents(__DIR__ . '/lang.json'), true) ?: [])) ?>);
}
</script>
```

### Step 2: Use in Alpine.js Component
In your Alpine.js component, use the helper method `t()`:

```javascript
function turnstileComponent() {
    return {
        subtab: 'dashboard',
        t(key, fallback = '', params = {}) {
            return (typeof window.t === 'function' ? window.t(key, fallback, params, 'cloudflare-turnstile') : (fallback || key));
        }
    };
}
```

In the HTML template:
```html
<h2 class="text-lg font-bold" x-text="t('header.title', 'Cloudflare Turnstile')">Cloudflare Turnstile</h2>
<p class="text-xs text-slate-500" x-text="t('header.subtitle', 'Smart bot protection')"></p>
<button x-text="t('config.save', 'Save')"></button>
```
