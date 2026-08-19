# 16. Database Schemas & Lifecycle Migrations (`install.sql`, `update.sql`, `uninstall.sql`)

NEXUS plugins can manage dedicated database tables throughout their installation, upgrade, and uninstallation lifecycles.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](16-Banco-de-Dados-e-Migracoes-SQL.pt-BR.md)
- 🇪🇸 [**Español (es)**](16-Base-de-Datos-y-Migraciones-SQL.es.md)

---

## 🗄️ 1. Lifecycle Files

| File | Execution Trigger | Purpose |
|---|---|---|
| `install.sql` | When the plugin is installed for the first time. | Creates plugin tables (`CREATE TABLE IF NOT EXISTS`). |
| `update.sql` | When the plugin is updated to a newer version. | Modifies schema (`ALTER TABLE`, `CREATE INDEX`). |
| `uninstall.sql` | When the plugin is completely removed by an Admin. | Drops tables and cleans up plugin records. |

---

## 🏷️ 2. Table Naming Conventions

All plugin tables must follow the naming standard:
`nx_{plugin_slug}_{entity}`

Example for `cloudflare-turnstile`:
* `nx_turnstile_logs`
* `nx_turnstile_stats`

### Example `install.sql`
```sql
CREATE TABLE IF NOT EXISTS `nx_my_plugin_logs` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `target` VARCHAR(255) NOT NULL,
    `status` VARCHAR(50) NOT NULL DEFAULT 'pending',
    `severity` INT NOT NULL DEFAULT 0,
    `metadata` JSON NULL,
    `user_id` INT NULL,
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX `idx_plugin_target` (`target`),
    INDEX `idx_plugin_created` (`created_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```
