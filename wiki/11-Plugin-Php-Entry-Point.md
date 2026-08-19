# 11. Plugin Entry Point (`plugin.php`)

The `plugin.php` file is the master bootstrapper of your plugin. It is loaded on every request where plugins are initialized and provides the hooks to register UI tabs, documentation, REST API actions, styles, scripts, and AI intelligence enrichers.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](11-Ponto-Entrada-Plugin-Php.pt-BR.md)
- 🇪🇸 [**Español (es)**](11-Punto-Entrada-Plugin-Php.es.md)

---

## 📋 1. Core Registration Methods

```php
<?php
defined('NX_LOADED') || die('Acesso direto não permitido.');

require_once __DIR__ . '/backend.php';

/**
 * 1. Register Navigation Tab in Sidebar/Top Menu
 */
PluginManager::registerTab(
    'my-plugin',                 // Unique Tab Slug
    'My Plugin',                 // Human-readable Title
    'plugins/my-plugin/tab.php', // Path to Alpine.js View
    'shield'                     // Lucide Icon Name (or icon.svg)
);

/**
 * 2. Register In-App Documentation
 */
PluginManager::registerDoc(
    'my-plugin',                 // Doc Slug
    'My Plugin Guide',           // Document Title
    'plugins/my-plugin/doc.md',  // Path to Markdown Document
    'book-open'                  // Icon Name
);

/**
 * 3. Register Custom REST API Actions
 * Accessible via /api.php?action=my_plugin_do_something
 */
PluginManager::registerAction('my_plugin_do_something', function() {
    $target = nx_sn_string($_GET['target'] ?? '', 255);
    $data = my_plugin_query_external_service($target);
    if ($data['ok']) {
        api_ok($data['data']);
    } else {
        api_err($data['error'] ?? 'Erro inesperado', $data['http_code'] ?? 400);
    }
});

/**
 * 4. Register Custom CSS / JS Assets (Optional)
 */
// PluginManager::registerCss('plugins/my-plugin/assets/style.css');
// PluginManager::registerJs('plugins/my-plugin/assets/app.js');

/**
 * 5. Register Intelligence Hub Enricher (AI Signal Provider)
 */
if (function_exists('nx_intel_register_enricher')) {
    nx_intel_register_enricher('my-plugin', ['domain', 'ip'], function(string $type, string $artifact, array $ctx) {
        // Return standardized intelligence signal
        return [];
    });
}
```
