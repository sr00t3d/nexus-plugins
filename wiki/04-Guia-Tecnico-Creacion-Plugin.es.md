# 04. Guía Técnica de Creación de Plugins NEXUS

Referencia técnica completa para el desarrollo de plugins en **NEXUS Intelligence Platform** con PHP 8.3, Alpine.js v3, Tailwind CSS y MySQL.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](04-Technical-Plugin-Creation-Guide.md)
- 🇧🇷 [**Português (pt-BR)**](04-Guia-Tecnico-Criacao-Plugin.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🏛️ 1. Estructura de Archivos

```
plugins/{slug}/
├── plugin.json         # Manifiesto y metadatos
├── plugin.php          # Punto de entrada (registra pestañas, docs, API)
├── backend.php         # Lógica de negocio y llamadas
├── tab.php             # Vista Alpine.js con pestaña de Configuración
├── lang.json           # Diccionario multi-idioma
├── doc.md              # Documentación interna
├── fastr.json          # Comandos de consola Fastr
├── icon.svg            # Icono vectorial
├── install.sql         # Esquema de instalación (opcional)
└── update.sql          # Migraciones de actualización (opcional)
```

---

## 💾 2. Base de Datos (`DB` Singleton)

Todas las consultas deben usar sentencias preparadas:
```php
$fila = DB::fetch("SELECT * FROM nx_tabla WHERE id = ? LIMIT 1", [$id]);
$id = DB::insert('nx_tabla', ['nombre' => nx_sn_string($nombre, 100)]);
```

---

## 🛡️ 3. Seguridad

* **Sanitización:** Utilice helpers `nx_sn_*()` (`nx_sn_string`, `nx_sn_int`, `nx_sn_email`, etc.).
* **Comandos Shell:** Ejecute exclusivamente mediante `nx_secure_exec_*()`.
* **Nonce CSP:** Incluya `nonce="<?= $csp_nonce ?>"` en etiquetas `<script>`.
