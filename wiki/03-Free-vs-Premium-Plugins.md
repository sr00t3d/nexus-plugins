# 03. Free vs Premium Plugins in NEXUS

This guide describes licensing models, monetization strategies, credential management, and mandatory quality standards for **Free**, **Freemium**, and **Commercial / Premium** plugins in the NEXUS ecosystem.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](03-Plugins-Gratis-e-Premium.pt-BR.md)
- 🇪🇸 [**Español (es)**](03-Plugins-Gratis-y-Premium.es.md)

---

## 🏛️ 1. Supported Plugin Business Models

| Model | Description | How It Works in NEXUS |
|---|---|---|
| 🟢 **Free / Open Source** | 100% free community tools | Free to download, open-source license (MIT, Apache-2.0, GPL). |
| 🟡 **Freemium / API-Tier** | Core features free; advanced features require provider API Key | Free installation; user inputs their external provider API key in the Settings tab (e.g. Shodan, VirusTotal, Similarweb). |
| 🟣 **Commercial / Premium** | Proprietary extensions with remote license key validation | Requires a valid license key or active subscription to activate features. |

---

## 🔑 2. Implementing License & API Key Validation

Whether integrating a third-party API (Freemium) or validating a commercial subscription (Premium), follow this standard architecture:

### Step 1: Storage via Database Singleton
Always persist credentials in `nx_config` or dedicated plugin tables:

```php
// backend.php

function my_plugin_get_api_key(): string {
    return (string) DB::getConfig('my_plugin_api_key', '');
}

function my_plugin_save_api_key(string $key): bool {
    $sanitized = nx_sn_string($key, 255);
    DB::setConfig('my_plugin_api_key', $sanitized);
    return true;
}
```

### Step 2: Remote License / Quota Verification
```php
function my_plugin_validate_license(string $licenseKey): array {
    if (empty($licenseKey)) {
        return ['ok' => false, 'error' => 'Chave de licença não configurada.', 'http_code' => 401];
    }

    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, 'https://api.my-saas.com/v1/license/verify');
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode(['license' => $licenseKey]));
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_TIMEOUT, 10);
    curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
    $res = curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);

    if ($code === 200) {
        $data = json_decode($res, true);
        return ['ok' => true, 'plan' => $data['plan'] ?? 'pro', 'expires_at' => $data['expires_at'] ?? null];
    }

    return ['ok' => false, 'error' => 'Licença inválida ou expirada.', 'http_code' => 403];
}
```

---

## 🛡️ 3. Mandatory Rules for Free & Premium Plugins

### ❌ Strict Prohibition of Mock / Fake Data
- **NEVER** return hardcoded demo arrays or simulated charts when credentials are missing.
- When an API key or license is unconfigured, API actions must return:
  ```json
  {
    "ok": false,
    "error": "API Key / Licença não configurada. Configure na aba Configurações.",
    "http_code": 401
  }
  ```
- Intelligence Hub enrichers must immediately return `[]` if no API key is present:
  ```php
  if ($apiKey === '') return [];
  ```

### ⚙️ Dedicated "Settings" Tab in Frontend (`tab.php`)
Every plugin that requires external credentials or configuration must feature a dedicated **Settings / Configurações** sub-tab in `tab.php`:
1. **Onboarding / How to Get Access Box:** Step-by-step instructions with direct links to the provider/developer console and plan requirements.
2. **Password Inputs:** Key/token fields with `type="password" autocomplete="off"`.
3. **Save Action:** Saves via `{plugin}_settings_save` with inline success/error feedback.
4. **Header Status Badge:** Interactive indicator showing connection status and linking directly to Settings when unconfigured.
