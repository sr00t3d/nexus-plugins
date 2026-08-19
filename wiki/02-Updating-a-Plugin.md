# 02. How to Update a Plugin in NEXUS

This guide explains how to release and publish updates for an existing plugin in the **NEXUS Central Registry**.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](02-Atualizar-Plugin.pt-BR.md)
- 🇪🇸 [**Español (es)**](02-Actualizar-Plugin.es.md)

---

## 🔢 1. Semantic Versioning (SemVer)

NEXUS strictly adheres to **Semantic Versioning** (`MAJOR.MINOR.PATCH`):
- **PATCH** (`1.0.0` $\rightarrow$ `1.0.1`): Bug fixes, CSS adjustments, typo corrections.
- **MINOR** (`1.0.1` $\rightarrow$ `1.1.0`): New features, new API actions, new views, backward-compatible DB changes.
- **MAJOR** (`1.1.0` $\rightarrow$ `2.0.0`): Breaking architectural changes, major database overhauls.

---

## 📝 2. Updating Source Files

1. Update the `version` field in `plugin.json`:
   ```json
   {
     "name": "My Plugin",
     "slug": "my-plugin",
     "version": "1.1.0",
     ...
   }
   ```
2. Update the `version` reference in `lang.json` and `backend.php` if applicable.
3. Update `doc.md` and your standalone repo's `README.md` with release notes.

---

## 🗄️ 3. Database Migrations (`update.sql` & `update.php`)

If your update requires database changes (new tables, added columns, indexes), provide migration files inside your plugin root:

* **`update.sql`**: Executed automatically during plugin upgrade:
  ```sql
  -- Example: Adding a new column and index
  ALTER TABLE nx_my_plugin_data ADD COLUMN last_checked_at DATETIME NULL;
  CREATE INDEX idx_my_plugin_date ON nx_my_plugin_data (last_checked_at);
  ```
* **`update.php`** (Optional): Executed for programmatic migrations (e.g. data re-formatting, secret encryption):
  ```php
  <?php
  defined('NX_LOADED') || die();
  // Perform data transformations
  ```

---

## 📦 4. Building the New Release Package

Package the update as `{slug}-{new_version}.zip`:

```bash
cd plugins/my-plugin
cd ..
zip -r my-plugin-1.1.0.zip my-plugin/ -x "*.git*" "*.github*" "*node_modules*" "*.DS_Store*" "*tests*"
```

---

## 🚀 5. Submitting the Update

1. **Via GitHub Issue Form:** Open [**Issues → New Issue → 🔄 Atualização de Plugin Existente**](https://github.com/sr00t3d/nexus-plugins/issues/new?template=update_plugin.yml) and paste the changelog.
2. **Via Pull Request:** Submit a PR adding `my-plugin-1.1.0.zip` to the root of `sr00t3d/nexus-plugins`.
   > **Note:** Do NOT delete previous version archives (e.g. `my-plugin-1.0.0.zip`). Keep them so historical rollback remains possible!

---

## 🔄 6. How NEXUS Instances Detect & Apply Updates

1. The CI updates `catalog.json`.
2. When a user opens **Admin → Gestão de Plugins**, NEXUS compares the installed version with the remote catalog (`compareVersions('1.0.0', '1.1.0')`).
3. An amber **"Atualização / Update"** badge appears with an active **"Atualizar"** button.
4. Clicking **Atualizar** downloads `my-plugin-1.1.0.zip`, replaces files in `plugins/my-plugin/`, executes `update.sql`/`update.php`, and updates the installed registry seamlessly.
