# 07. Traduções e Multi-Idioma (`lang.json`)

O NEXUS possui suporte nativo a internacionalização (i18n). Todo plugin deve incluir um arquivo `lang.json` contendo no mínimo os idiomas **Português (`pt_BR`)** e **Inglês (`en_US`)**, com suporte opcional a **Espanhol (`es_ES`)**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](07-Internationalization-Lang-Json.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](07-Internacionalizacion-Lang-Json.es.md)

---

## 📋 1. Esquema do `lang.json`

Salve o arquivo `lang.json` na raiz do seu plugin:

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
      "save": "Salvar Configuração",
      "saved_success": "Configurações salvas com sucesso!"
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
      "save": "Save Settings",
      "saved_success": "Settings saved successfully!"
    }
  }
}
```

---

## 🎨 2. Registrando e Utilizando Traduções no `tab.php`

### Registro no Topo da View
```php
<script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
if (window.nexusRegisterPluginI18n) {
    window.nexusRegisterPluginI18n('cloudflare-turnstile', <?= json_encode(function_exists('nx_load_dictionary') ? nx_load_dictionary('cloudflare-turnstile') : (json_decode((string)@file_get_contents(__DIR__ . '/lang.json'), true) ?: [])) ?>);
}
</script>
```

### Uso no Componente Alpine.js
```javascript
function turnstileComponent() {
    return {
        t(key, fallback = '', params = {}) {
            return (typeof window.t === 'function' ? window.t(key, fallback, params, 'cloudflare-turnstile') : (fallback || key));
        }
    };
}
```
Na marcação HTML:
```html
<h2 x-text="t('header.title', 'Cloudflare Turnstile')">Cloudflare Turnstile</h2>
```
