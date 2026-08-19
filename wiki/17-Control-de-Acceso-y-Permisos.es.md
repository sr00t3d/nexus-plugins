# 17. Control de Acceso y Permisos

Control de permisos y verificación de roles para acciones de plugins en NEXUS.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](17-Plugin-Permissions-And-Access-Control.md)
- 🇧🇷 [**Português (pt-BR)**](17-Controle-de-Acesso-e-Permissoes.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🔒 1. Validación de Roles

Utilice `nx_is_admin()` para proteger endpoints administrativos en `plugin.php`.
