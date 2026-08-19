# 17. Controle de Acesso e Permissões

O NEXUS possui um sistema de controle de acesso baseado em funções (RBAC). Plugins podem proteger endpoints de API, restringir telas e validar privilégios de usuário.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](17-Plugin-Permissions-And-Access-Control.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](17-Control-de-Acceso-y-Permisos.es.md)

---

## 🔒 1. Protegendo Actions no `plugin.php`

```php
PluginManager::registerAction('meu_plugin_admin_apenas', function() {
    if (!isset($_SESSION['user_id'])) {
        api_err('Não autenticado.', 401);
    }
    if (function_exists('nx_is_admin') && !nx_is_admin()) {
        api_err('Acesso restrito a administradores.', 403);
    }
    api_ok(['sucesso' => true]);
});
```
