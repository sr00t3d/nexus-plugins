# 16. Banco de Dados e Migrações SQL (`install.sql`, `update.sql`, `uninstall.sql`)

Os plugins do NEXUS podem gerenciar tabelas dedicadas através de scripts SQL executados no ciclo de vida de instalação, atualização e desinstalação.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](16-Database-Schema-And-Lifecycle-Migrations.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](16-Base-de-Datos-y-Migraciones-SQL.es.md)

---

## 🗄️ 1. Arquivos de Ciclo de Vida

* `install.sql`: Executado na primeira instalação (`CREATE TABLE IF NOT EXISTS`).
* `update.sql`: Executado automaticamente no upgrade (`ALTER TABLE`, `CREATE INDEX`).
* `uninstall.sql`: Executado na desinstalação para limpeza de dados (`DROP TABLE IF EXISTS`).

---

## 🏷️ 2. Convenção de Nomes de Tabelas

Todas as tabelas de plugins devem iniciar com o prefixo: `nx_{slug_do_plugin}_{tabela}`.
Exemplo: `nx_meu_plugin_historico`.
