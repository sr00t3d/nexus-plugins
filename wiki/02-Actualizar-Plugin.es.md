# 02. Cómo Actualizar un Plugin en NEXUS

Esta guía explica cómo publicar actualizaciones de plugins existentes en la **Central de NEXUS**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](02-Updating-a-Plugin.md)
- 🇧🇷 [**Português (pt-BR)**](02-Atualizar-Plugin.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🔢 1. Versionado Semántico (SemVer)

- **PATCH** (`1.0.0` $\rightarrow$ `1.0.1`): Corrección de errores y ajustes menores.
- **MINOR** (`1.0.1` $\rightarrow$ `1.1.0`): Nuevas funciones y acciones retrocompatibles.
- **MAJOR** (`1.1.0` $\rightarrow$ `2.0.0`): Cambios estructurales importantes.

---

## 📝 2. Actualización de Archivos

1. Actualice la clave `version` en `plugin.json` y `lang.json`.
2. Proporcione `update.sql` o `update.php` si se requieren migraciones de base de datos.
3. Empaque la nueva versión como `{slug}-{nueva_version}.zip` (ej: `mi-plugin-1.1.0.zip`).
4. Envíe mediante el [Formulario de Actualización](https://github.com/sr00t3d/nexus-plugins/issues/new?template=update_plugin.yml) o abriendo un Pull Request sin eliminar las versiones anteriores.
