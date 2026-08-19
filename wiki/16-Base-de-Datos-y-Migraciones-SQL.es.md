# 16. Base de Datos y Migraciones SQL (`install.sql`, `update.sql`)

Guía de ciclo de vida de bases de datos para plugins en NEXUS.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](16-Database-Schema-And-Lifecycle-Migrations.md)
- 🇧🇷 [**Português (pt-BR)**](16-Banco-de-Dados-e-Migracoes-SQL.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🗄️ 1. Archivos SQL

* `install.sql`: Creación inicial de tablas con prefijo `nx_{plugin}_*`.
* `update.sql`: Migraciones de actualización de versión.
* `uninstall.sql`: Limpieza al desinstalar.
