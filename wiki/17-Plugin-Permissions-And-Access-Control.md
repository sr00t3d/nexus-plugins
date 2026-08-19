# 17. Plugin Permissions & Access Control

NEXUS includes a fine-grained Role-Based Access Control (RBAC) system. Plugins can guard API endpoints, restrict UI tabs, and verify user capabilities.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](17-Controle-de-Acesso-e-Permissoes.pt-BR.md)
- 🇪🇸 [**Español (es)**](17-Control-de-Acceso-y-Permisos.es.md)

---

## 🔒 1. Guarding API Actions in `plugin.php`

```php
PluginManager::registerAction('my_plugin_admin_action', function() {
    // 1. Verify user is logged in
    if (!isset($_SESSION['user_id'])) {
        api_err('Não autenticado.', 401);
    }

    // 2. Verify admin permission
    if (function_exists('nx_is_admin') && !nx_is_admin()) {
        api_err('Acesso restrito a administradores.', 403);
    }

    // Proceed with privileged action
    api_ok(['success' => true]);
});
```

---

## 👥 2. Profile Permissions (`nx_profile_permissions`)

Administrators can toggle plugin access per user role via **Admin → Perfis & Permissões**. When a plugin is registered, NEXUS automatically registers its slug as a permission node.
