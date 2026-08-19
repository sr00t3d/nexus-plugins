# 04. Technical Plugin Creation Guide

This is the comprehensive technical reference for developing plugins for the **NEXUS Intelligence Platform** using PHP 8.3, Alpine.js v3, Tailwind CSS, MySQL, and the NEXUS Core Architecture.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](04-Guia-Tecnico-Criacao-Plugin.pt-BR.md)
- 🇪🇸 [**Español (es)**](04-Guia-Tecnico-Creacion-Plugin.es.md)

---

## 🏛️ 1. Plugin Directory Architecture

Every plugin resides in its own subfolder inside `plugins/{slug}/`:

```
plugins/{slug}/
├── plugin.json         # [Required] Plugin manifest & metadata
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

---

## 📋 2. Plugin Manifest (`plugin.json`)

The manifest contains metadata used for discovery, categorization, and permission management:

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

## 🔌 3. Plugin Entry Point (`plugin.php`)

The `plugin.php` file is executed when the plugin is loaded by the Core `PluginManager`. It registers UI tabs, documentation, REST API endpoints, and intelligence enrichers:

```php
<?php
defined('NX_LOADED') || die('Acesso direto não permitido.');

require_once __DIR__ . '/backend.php';

// 1. Register Main Navigation Tab
PluginManager::registerTab(
    'my-plugin',              // Tab Slug
    'My Plugin',              // Tab Title
    'plugins/my-plugin/tab.php', // View Path
    'shield'                  // Lucide Icon Name
);

// 2. Register Documentation
PluginManager::registerDoc(
    'my-plugin',
    'My Plugin',
    'plugins/my-plugin/doc.md',
    'book-open'
);

// 3. Register Custom REST API Actions
PluginManager::registerAction('my_plugin_fetch_data', function() {
    $target = nx_sn_string($_GET['target'] ?? '', 255);
    $result = my_plugin_query_data($target);
    if ($result['ok']) {
        api_ok($result['data']);
    } else {
        api_err($result['error'] ?? 'Erro ao consultar dados', $result['http_code'] ?? 400);
    }
});

PluginManager::registerAction('my_plugin_settings_save', function() {
    $body = json_decode(file_get_contents('php://input'), true) ?: [];
    $apiKey = nx_sn_string($body['api_key'] ?? '', 255);
    my_plugin_save_api_key($apiKey);
    api_ok(['saved' => true]);
});
```

---

## 💾 4. Database Access via Singleton (`DB` Class)

NEXUS uses a static PDO singleton wrapper (`DB` class). Direct `mysql_*` or raw string concatenation is strictly prohibited:

```php
// backend.php

// 1. Single record lookup (Prepared Statement)
$row = DB::fetch("SELECT * FROM nx_my_table WHERE id = ? LIMIT 1", [$id]);

// 2. Multiple records query
$rows = DB::fetchAll("SELECT * FROM nx_my_table WHERE status = ? ORDER BY created_at DESC", ['active']);

// 3. Insert record
$newId = DB::insert('nx_my_table', [
    'title'      => nx_sn_string($title, 100),
    'created_at' => date('Y-m-d H:i:s')
]);

// 4. Update record
DB::update('nx_my_table', ['status' => 'completed'], ['id' => $id]);

// 5. Global / Plugin Key-Value Storage
DB::setConfig('my_plugin_config', ['timeout' => 30, 'enabled' => true]);
$config = DB::getConfig('my_plugin_config', ['timeout' => 15]);
```

---

## 🛡️ 5. Sanitization & Safe Shell Execution

NEXUS provides strict security helpers in `nx-config.php`:

### Input Sanitization (`nx_sn_*`)
```php
$cleanString = nx_sn_string($input, 255);
$cleanInt    = nx_sn_int($input, 1, 100);
$cleanEmail  = nx_sn_email($input);
$cleanUrl    = nx_sn_url($input);
$cleanDomain = nx_sn_domain($input);
$cleanIp     = nx_sn_ip($input);
$cleanHash   = nx_sn_hash($input); // md5, sha1, sha256
```

### Safe Shell Execution (`nx_secure_exec_*`)
Direct execution (`shell_exec`, `system`, `passthru`) is prohibited:
```php
// Executes a command with escaped arguments and timeout
$result = nx_secure_exec_cmd('nmap', ['-sV', '-p', '80,443', $targetIp], 30);
// Returns: ['ok' => true, 'output' => '...', 'exit_code' => 0]
```

---

## 🎨 6. Frontend Component Architecture (`tab.php`)

NEXUS frontends use **Alpine.js v3 + Tailwind CSS**. All script tags must include the `$csp_nonce` attribute:

```php
<?php
defined('NX_LOADED') || die('Acesso direto não permitido.');
?>
<script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
if (window.nexusRegisterPluginI18n) {
    window.nexusRegisterPluginI18n('my-plugin', <?= json_encode(function_exists('nx_load_dictionary') ? nx_load_dictionary('my-plugin') : (json_decode((string)@file_get_contents(__DIR__ . '/lang.json'), true) ?: [])) ?>);
}
</script>

<template x-if="activeTab === 'my-plugin'">
    <div class="animate-fade-in space-y-6 pb-20 max-w-7xl mx-auto" x-data="myPluginComponent()">
        <!-- Header -->
        <div class="bg-white rounded-[2rem] border border-slate-100 p-6 shadow-sm flex items-center justify-between">
            <div class="flex items-center gap-3">
                <div class="p-3 bg-indigo-50 rounded-2xl border border-indigo-100 text-indigo-600">
                    <svg class="w-6 h-6"><use href="assets/icons/icons.svg#shield"></use></svg>
                </div>
                <div>
                    <h2 class="text-lg font-bold text-slate-800" x-text="t('header.title', 'My Plugin')">My Plugin</h2>
                    <p class="text-xs text-slate-500 font-medium" x-text="t('header.subtitle', 'Plugin description')">Plugin description</p>
                </div>
            </div>
            
            <!-- Tab Navigation -->
            <div class="flex items-center gap-1.5 bg-slate-100 p-1 rounded-2xl">
                <button @click="subtab = 'dashboard'" :class="subtab === 'dashboard' ? 'bg-white text-indigo-600 shadow-sm' : 'text-slate-500'" class="px-3.5 py-1.5 rounded-xl text-xs font-bold transition">Dashboard</button>
                <button @click="subtab = 'config'" :class="subtab === 'config' ? 'bg-white text-indigo-600 shadow-sm' : 'text-slate-500'" class="px-3.5 py-1.5 rounded-xl text-xs font-bold transition">Configurações</button>
            </div>
        </div>

        <!-- Mandatory Settings Sub-tab -->
        <div x-show="subtab === 'config'" class="bg-white rounded-[2rem] border border-slate-100 p-6 shadow-sm space-y-4">
            <h3 class="text-sm font-bold text-slate-800">Configurações da API</h3>
            <input type="password" autocomplete="off" x-model="apiKey" placeholder="Insira sua API Key..." class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-2.5 text-xs">
            <button @click="saveSettings()" class="px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-xs font-bold transition">Salvar</button>
        </div>
    </div>
</template>

<script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
function myPluginComponent() {
    return {
        subtab: 'dashboard',
        apiKey: '',
        t(key, fallback = '', params = {}) {
            return (typeof window.t === 'function' ? window.t(key, fallback, params, 'my-plugin') : (fallback || key));
        },
        async saveSettings() {
            const r = await fetch('api.php?action=my_plugin_settings_save', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': 'Bearer ' + (window.API_KEY || '')
                },
                body: JSON.stringify({ api_key: this.apiKey })
            });
            const d = await r.json();
            if (d.ok) alert('Configurações salvas com sucesso!');
        }
    };
}
</script>
```

---

## ⚡ 7. Fastr Terminal Slash Commands (`fastr.json`)

Expose terminal commands to the NEXUS Fastr console:

```json
{
  "commands": [
    {
      "command": "/my-plugin",
      "description": "Executa consulta rápida no My Plugin",
      "action": "my_plugin_fetch_data",
      "usage": "/my-plugin <alvo>"
    }
  ]
}
```
