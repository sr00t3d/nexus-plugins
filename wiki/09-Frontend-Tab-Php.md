# 09. Frontend Interface (`tab.php`)

The `tab.php` file defines the user interface rendered in NEXUS when the user navigates to your plugin. Built using **Alpine.js v3** and **Tailwind CSS**, it must be responsive, modern, and include the mandatory **Settings** tab.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](09-Interface-Frontend-Tab-Php.pt-BR.md)
- 🇪🇸 [**Español (es)**](09-Interfaz-Frontend-Tab-Php.es.md)

---

## 🏗️ 1. Complete `tab.php` Anatomy

```php
<?php
defined('NX_LOADED') || die('Acesso direto não permitido.');
?>
<!-- 1. Dictionary Registration (Always first) -->
<script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
if (window.nexusRegisterPluginI18n) {
    window.nexusRegisterPluginI18n('my-plugin', <?= json_encode(function_exists('nx_load_dictionary') ? nx_load_dictionary('my-plugin') : (json_decode((string)@file_get_contents(__DIR__ . '/lang.json'), true) ?: [])) ?>);
}
</script>

<!-- 2. Main Alpine.js View -->
<template x-if="activeTab === 'my-plugin'">
    <div class="animate-fade-in space-y-6 pb-20 max-w-7xl mx-auto" x-data="myPluginComponent()">
        
        <!-- Header & Top Navigation -->
        <div class="bg-white rounded-[2rem] border border-slate-100 p-6 shadow-sm flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
            <div class="flex items-center gap-3">
                <div class="p-3 bg-indigo-50 rounded-2xl border border-indigo-100 text-indigo-600">
                    <svg class="w-6 h-6"><use href="assets/icons/icons.svg#shield"></use></svg>
                </div>
                <div>
                    <h2 class="text-lg font-bold text-slate-800" x-text="t('header.title', 'My Plugin')">My Plugin</h2>
                    <p class="text-xs text-slate-500 font-medium" x-text="t('header.subtitle', 'Plugin description')">Plugin description</p>
                </div>
            </div>

            <!-- Subtab Navigation -->
            <div class="flex items-center gap-1.5 bg-slate-100 p-1 rounded-2xl">
                <button @click="subtab = 'dashboard'" :class="subtab === 'dashboard' ? 'bg-white text-indigo-600 shadow-sm font-bold' : 'text-slate-500 font-medium'" class="px-4 py-2 rounded-xl text-xs transition">Dashboard</button>
                <button @click="subtab = 'config'" :class="subtab === 'config' ? 'bg-white text-indigo-600 shadow-sm font-bold' : 'text-slate-500 font-medium'" class="px-4 py-2 rounded-xl text-xs transition">Configurações</button>
            </div>
        </div>

        <!-- Subtab 1: Main Dashboard -->
        <div x-show="subtab === 'dashboard'" class="space-y-6">
            <div class="bg-white rounded-[2rem] border border-slate-100 p-6 shadow-sm">
                <h3 class="text-sm font-bold text-slate-800 mb-4">Painel Principal</h3>
                <!-- Plugin interactive widgets -->
            </div>
        </div>

        <!-- Subtab 2: Mandatory Settings Tab -->
        <div x-show="subtab === 'config'" class="space-y-6">
            <div class="bg-white rounded-[2rem] border border-slate-100 p-6 shadow-sm space-y-6">
                <div>
                    <h3 class="text-base font-bold text-slate-800">Configurações da API</h3>
                    <p class="text-xs text-slate-500 mt-1">Configure suas chaves de acesso para ativar os recursos do plugin.</p>
                </div>

                <!-- Onboarding Instructions Box -->
                <div class="bg-indigo-50/50 border border-indigo-100 rounded-2xl p-5 space-y-3">
                    <h4 class="text-xs font-bold text-indigo-900 flex items-center gap-2">
                        <span>ℹ️</span> Como obter sua API Key
                    </h4>
                    <ol class="text-xs text-indigo-800/80 space-y-1.5 list-decimal list-inside">
                        <li>Acesse o console oficial em <a href="https://provider.com" target="_blank" class="font-bold underline text-indigo-600">provider.com</a>.</li>
                        <li>Navegue até a seção <strong>API Keys</strong> e gere um novo token.</li>
                        <li>Cole o token no campo abaixo e clique em <strong>Salvar</strong>.</li>
                    </ol>
                </div>

                <!-- Password Input -->
                <div class="space-y-2">
                    <label class="text-xs font-bold text-slate-700">API Key / Token Secreto</label>
                    <input type="password" autocomplete="off" x-model="apiKey" placeholder="Insira sua chave de API..." class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-2.5 text-xs focus:ring-2 focus:ring-indigo-500 focus:outline-none">
                </div>

                <!-- Action Button & Inline Feedback -->
                <div class="flex items-center gap-4">
                    <button @click="saveSettings()" :disabled="saving" class="px-5 py-2.5 bg-indigo-600 hover:bg-indigo-700 disabled:opacity-50 text-white rounded-xl text-xs font-bold transition flex items-center gap-2">
                        <span x-text="saving ? 'Salvando...' : 'Salvar Configurações'"></span>
                    </button>
                    <span x-show="feedbackMessage" :class="feedbackError ? 'text-rose-600' : 'text-emerald-600'" class="text-xs font-semibold" x-text="feedbackMessage"></span>
                </div>
            </div>
        </div>

    </div>
</template>

<!-- 3. Alpine.js Component Script (With CSP Nonce) -->
<script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
function myPluginComponent() {
    return {
        subtab: 'dashboard',
        apiKey: '',
        saving: false,
        feedbackMessage: '',
        feedbackError: false,

        init() {
            this.loadSettings();
        },

        t(key, fallback = '', params = {}) {
            return (typeof window.t === 'function' ? window.t(key, fallback, params, 'my-plugin') : (fallback || key));
        },

        async loadSettings() {
            try {
                const r = await fetch('api.php?action=my_plugin_settings_get', {
                    headers: { 'Authorization': 'Bearer ' + (window.API_KEY || '') }
                });
                const d = await r.json();
                if (d.ok && d.data) {
                    this.apiKey = d.data.has_key ? '••••••••••••••••' : '';
                }
            } catch (e) {
                console.error(e);
            }
        },

        async saveSettings() {
            this.saving = true;
            this.feedbackMessage = '';
            try {
                const r = await fetch('api.php?action=my_plugin_settings_save', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'Authorization': 'Bearer ' + (window.API_KEY || '')
                    },
                    body: JSON.stringify({ api_key: this.apiKey })
                });
                const d = await r.json();
                if (d.ok) {
                    this.feedbackError = false;
                    this.feedbackMessage = 'Configurações salvas com sucesso!';
                } else {
                    this.feedbackError = true;
                    this.feedbackMessage = d.error || 'Erro ao salvar configurações.';
                }
            } catch (e) {
                this.feedbackError = true;
                this.feedbackMessage = 'Falha na conexão com o servidor.';
            } finally {
                this.saving = false;
            }
        }
    };
}
</script>
```
