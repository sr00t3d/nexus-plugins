# 11. Punto de Entrada del Plugin (`plugin.php`)

El archivo `plugin.php` es el cargador principal del plugin en NEXUS.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](11-Plugin-Php-Entry-Point.md)
- 🇧🇷 [**Português (pt-BR)**](11-Ponto-Entrada-Plugin-Php.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 📋 1. Métodos de Registro

```php
PluginManager::registerTab('mi-plugin', 'Mi Plugin', 'plugins/mi-plugin/tab.php', 'shield');
PluginManager::registerDoc('mi-plugin', 'Guía del Plugin', 'plugins/mi-plugin/doc.md', 'book-open');
PluginManager::registerAction('mi_plugin_accion', function() {
    api_ok(['resultado' => 'ok']);
});
```
