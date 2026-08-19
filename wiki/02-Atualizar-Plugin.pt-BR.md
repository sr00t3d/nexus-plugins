# 02. Como Atualizar um Plugin no NEXUS

Este guia explica como lançar e publicar atualizações de plugins existentes na **Central do NEXUS**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](02-Updating-a-Plugin.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](02-Actualizar-Plugin.es.md)

---

## 🔢 1. Versionamento Semântico (SemVer)

O NEXUS utiliza estritamente o padrão **SemVer** (`MAJOR.MINOR.PATCH`):
- **PATCH** (`1.0.0` $\rightarrow$ `1.0.1`): Correções de bugs, ajustes de CSS, correções textuais.
- **MINOR** (`1.0.1` $\rightarrow$ `1.1.0`): Novas funcionalidades, novas actions de API, novas telas, alterações de banco retrocompatíveis.
- **MAJOR** (`1.1.0` $\rightarrow$ `2.0.0`): Mudanças arquiteturais ou grandes reformulações de schema.

---

## 📝 2. Atualizando os Arquivos de Origem

1. Atualize a chave `version` no `plugin.json`:
   ```json
   {
     "name": "Meu Plugin",
     "slug": "meu-plugin",
     "version": "1.1.0",
     ...
   }
   ```
2. Atualize referências de versão no `lang.json` e `backend.php` se necessário.
3. Atualize o `doc.md` com as notas da nova versão.

---

## 🗄️ 3. Migrações de Banco de Dados (`update.sql` e `update.php`)

Se a atualização exigir alterações de banco (novas tabelas, novas colunas ou índices), forneça scripts de migração na raiz do plugin:

* **`update.sql`**: Executado automaticamente durante o upgrade:
  ```sql
  -- Exemplo: Adicionando nova coluna e índice
  ALTER TABLE nx_meu_plugin_dados ADD COLUMN ultima_verificacao DATETIME NULL;
  CREATE INDEX idx_plugin_data ON nx_meu_plugin_dados (ultima_verificacao);
  ```
* **`update.php`** (Opcional): Executado para migrações programáticas complexas (ex: reestruturação de dados, encriptação de segredos):
  ```php
  <?php
  defined('NX_LOADED') || die();
  // Transformações de dados
  ```

---

## 📦 4. Gerando o Novo Pacote de Release

Empacote a nova versão com o nome `{slug}-{nova_versao}.zip`:

```bash
cd plugins/meu-plugin
cd ..
zip -r meu-plugin-1.1.0.zip meu-plugin/ -x "*.git*" "*.github*" "*node_modules*" "*.DS_Store*" "*tests*"
```

---

## 🚀 5. Enviando a Atualização

1. **Via Formulário de Issue:** Acesse [**Issues → New Issue → 🔄 Atualização de Plugin Existente**](https://github.com/sr00t3d/nexus-plugins/issues/new?template=update_plugin.yml) informando as mudanças.
2. **Via Pull Request:** Submeta um PR adicionando `meu-plugin-1.1.0.zip` na raiz de `sr00t3d/nexus-plugins`.
   > **Importante:** NÃO delete as versões anteriores (ex: `meu-plugin-1.0.0.zip`). Mantenha-as no repositório para permitir histórico e rollback!

---

## 🔄 6. Como o NEXUS Detecta e Aplica Atualizações

1. A GitHub Action atualiza o `catalog.json`.
2. Ao acessar **Admin → Gestão de Plugins**, o NEXUS compara a versão instalada com a versão remota (`compareVersions('1.0.0', '1.1.0')`).
3. Um badge âmbar **"Atualização"** aparece com o botão **"Atualizar"**.
4. Ao clicar em **Atualizar**, o NEXUS baixa o pacote `meu-plugin-1.1.0.zip`, substitui os arquivos em `plugins/meu-plugin/` e roda o `update.sql`/`update.php` automaticamente!
