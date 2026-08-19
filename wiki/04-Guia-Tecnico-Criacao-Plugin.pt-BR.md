# 04. Guia Técnico de Criação de Plugins NEXUS

Referência técnica completa para o desenvolvimento de plugins para o **NEXUS Intelligence Platform** utilizando PHP 8.3, Alpine.js v3, Tailwind CSS, MySQL e o ecossistema de segurança NEXUS.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](04-Technical-Plugin-Creation-Guide.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](04-Guia-Tecnico-Creacion-Plugin.es.md)

---

## 🏛️ 1. Arquitetura de Diretórios de um Plugin

Cada plugin reside em sua própria subpasta dentro de `plugins/{slug}/`:

```
plugins/{slug}/
├── plugin.json         # [Obrigatório] Manifesto e metadados
├── plugin.php          # [Obrigatório] Entry point (registra aba, docs, actions de API e enrichers)
├── backend.php         # [Obrigatório] Lógica de negócio, chamadas de API e métodos de DB
├── tab.php             # [Obrigatório] Interface Alpine.js com aba obrigatória de Configurações
├── lang.json           # [Obrigatório] Dicionário multi-idioma (pt_BR e en_US)
├── doc.md              # [Obrigatório] Documentação interna em Markdown
├── fastr.json          # [Obrigatório] Definições de comandos slash do terminal Fastr
├── icon.svg            # [Obrigatório] Ícone vetorial SVG
├── README.md           # [Obrigatório] Documentação técnica em inglês
├── README.pt-BR.md     # [Obrigatório] Documentação técnica em português
├── install.sql         # [Opcional] Schema inicial do banco (CREATE TABLE IF NOT EXISTS)
├── update.sql          # [Opcional] Schema de migração incremental (ALTER TABLE, CREATE INDEX)
└── uninstall.sql       # [Opcional] Queries de limpeza na desinstalação
```

---

## 📋 2. Manifesto do Plugin (`plugin.json`)

O manifesto define metadados essenciais para catálogo, permissões e categorias:

```json
{
  "name": "Cloudflare Turnstile",
  "slug": "cloudflare-turnstile",
  "version": "1.1.0",
  "description": "Proteção inteligente contra bots sem CAPTCHA e widget de verificação interativa Turnstile.",
  "author": "NEXUS Core Team",
  "author_url": "https://github.com/sr00t3d",
  "website": "https://developers.cloudflare.com/turnstile/",
  "category": "Segurança",
  "icon": "icon.svg",
  "is_core": false
}
```

---

## 🔌 3. Entry Point do Plugin (`plugin.php`)

Executado pelo `PluginManager` durante o carregamento de plugins ativos:

```php
<?php
defined('NX_LOADED') || die('Acesso direto não permitido.');

require_once __DIR__ . '/backend.php';

// 1. Registra a Aba Principal de Navegação
PluginManager::registerTab(
    'meu-plugin',              // Slug da aba
    'Meu Plugin',              // Título visível
    'plugins/meu-plugin/tab.php', // Caminho da view
    'shield'                  // Ícone Lucide
);

// 2. Registra a Documentação
PluginManager::registerDoc(
    'meu-plugin',
    'Meu Plugin',
    'plugins/meu-plugin/doc.md',
    'book-open'
);

// 3. Registra Endpoints REST na API
PluginManager::registerAction('meu_plugin_consultar', function() {
    $alvo = nx_sn_string($_GET['target'] ?? '', 255);
    $res = meu_plugin_executar_busca($alvo);
    if ($res['ok']) {
        api_ok($res['data']);
    } else {
        api_err($res['error'] ?? 'Erro na consulta', $res['http_code'] ?? 400);
    }
});

PluginManager::registerAction('meu_plugin_settings_save', function() {
    $body = json_decode(file_get_contents('php://input'), true) ?: [];
    $apiKey = nx_sn_string($body['api_key'] ?? '', 255);
    meu_plugin_salvar_chave($apiKey);
    api_ok(['saved' => true]);
});
```

---

## 💾 4. Acesso ao Banco via Singleton (`DB` Class)

Todas as operações de banco devem utilizar o wrapper PDO estático `DB`. Concatenação direta de strings em SQL é proibida:

```php
// backend.php

// 1. Consulta de registro único (Prepared Statement)
$linha = DB::fetch("SELECT * FROM nx_minha_tabela WHERE id = ? LIMIT 1", [$id]);

// 2. Consulta de múltiplos registros
$linhas = DB::fetchAll("SELECT * FROM nx_minha_tabela WHERE status = ? ORDER BY criado_em DESC", ['ativo']);

// 3. Inserção
$novoId = DB::insert('nx_minha_tabela', [
    'titulo'    => nx_sn_string($titulo, 100),
    'criado_em' => date('Y-m-d H:i:s')
]);

// 4. Atualização
DB::update('nx_minha_tabela', ['status' => 'concluido'], ['id' => $id]);

// 5. Configuração Chave-Valor
DB::setConfig('meu_plugin_config', ['timeout' => 30, 'ativo' => true]);
$config = DB::getConfig('meu_plugin_config', ['timeout' => 15]);
```

---

## 🛡️ 5. Sanitização e Execuções Seguras

### Sanitização de Parâmetros (`nx_sn_*`)
```php
$texto    = nx_sn_string($input, 255);
$numero   = nx_sn_int($input, 1, 100);
$email    = nx_sn_email($input);
$url      = nx_sn_url($input);
$dominio  = nx_sn_domain($input);
$ip       = nx_sn_ip($input);
$hash     = nx_sn_hash($input); // md5, sha1, sha256
```

### Execução Segura de Comandos Shell (`nx_secure_exec_*`)
```php
// Executa comando com argumentos escapados e timeout controlado
$resultado = nx_secure_exec_cmd('nmap', ['-sV', '-p', '80,443', $targetIp], 30);
// Retorno: ['ok' => true, 'output' => '...', 'exit_code' => 0]
```

---

## 🎨 6. Arquitetura de Frontend (`tab.php`)

```php
<?php
defined('NX_LOADED') || die('Acesso direto não permitido.');
?>
<script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
if (window.nexusRegisterPluginI18n) {
    window.nexusRegisterPluginI18n('meu-plugin', <?= json_encode(function_exists('nx_load_dictionary') ? nx_load_dictionary('meu-plugin') : (json_decode((string)@file_get_contents(__DIR__ . '/lang.json'), true) ?: [])) ?>);
}
</script>

<template x-if="activeTab === 'meu-plugin'">
    <div class="animate-fade-in space-y-6 pb-20 max-w-7xl mx-auto" x-data="meuPluginComponent()">
        <div class="bg-white rounded-[2rem] border border-slate-100 p-6 shadow-sm flex items-center justify-between">
            <div class="flex items-center gap-3">
                <div class="p-3 bg-indigo-50 rounded-2xl border border-indigo-100 text-indigo-600">
                    <svg class="w-6 h-6"><use href="assets/icons/icons.svg#shield"></use></svg>
                </div>
                <div>
                    <h2 class="text-lg font-bold text-slate-800" x-text="t('header.title', 'Meu Plugin')">Meu Plugin</h2>
                    <p class="text-xs text-slate-500 font-medium" x-text="t('header.subtitle', 'Descrição do plugin')">Descrição do plugin</p>
                </div>
            </div>
            
            <div class="flex items-center gap-1.5 bg-slate-100 p-1 rounded-2xl">
                <button @click="subtab = 'dashboard'" :class="subtab === 'dashboard' ? 'bg-white text-indigo-600 shadow-sm' : 'text-slate-500'" class="px-3.5 py-1.5 rounded-xl text-xs font-bold transition">Dashboard</button>
                <button @click="subtab = 'config'" :class="subtab === 'config' ? 'bg-white text-indigo-600 shadow-sm' : 'text-slate-500'" class="px-3.5 py-1.5 rounded-xl text-xs font-bold transition">Configurações</button>
            </div>
        </div>

        <div x-show="subtab === 'config'" class="bg-white rounded-[2rem] border border-slate-100 p-6 shadow-sm space-y-4">
            <h3 class="text-sm font-bold text-slate-800">Configurações de API</h3>
            <input type="password" autocomplete="off" x-model="apiKey" placeholder="Insira sua API Key..." class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-2.5 text-xs">
            <button @click="salvarConfig()" class="px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-xs font-bold transition">Salvar</button>
        </div>
    </div>
</template>

<script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
function meuPluginComponent() {
    return {
        subtab: 'dashboard',
        apiKey: '',
        t(key, fallback = '', params = {}) {
            return (typeof window.t === 'function' ? window.t(key, fallback, params, 'meu-plugin') : (fallback || key));
        },
        async salvarConfig() {
            const r = await fetch('api.php?action=meu_plugin_settings_save', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': 'Bearer ' + (window.API_KEY || '')
                },
                body: JSON.stringify({ api_key: this.apiKey })
            });
            const d = await r.json();
            if (d.ok) alert('Configurações salvas!');
        }
    };
}
</script>
```

---

## ⚡ 7. Comandos Slash do Terminal Fastr (`fastr.json`)

```json
{
  "commands": [
    {
      "command": "/meu-plugin",
      "description": "Executa consulta rápida no Meu Plugin",
      "action": "meu_plugin_consultar",
      "usage": "/meu-plugin <alvo>"
    }
  ]
}
```
