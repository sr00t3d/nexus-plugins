[![NEXUS Platform](https://img.shields.io/badge/NEXUS-Platform-0052cc.svg)](https://github.com/sr00t3d/nexus) [![Plugin Standard](https://img.shields.io/badge/Plugin%20Standard-v4.2-emerald.svg)](https://github.com/sr00t3d/nexus) [![Submit Plugin](https://img.shields.io/badge/Submit%20Plugin-Form-indigo.svg)](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml) [![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) **Idiomas:** [English](README.md) | [Português](README.pt-BR.md) | **Español**

# NEXUS Plugins

El catálogo oficial donde las instancias NEXUS descubren, instalan y actualizan plugins en un clic, y donde los desarrolladores envían plugins y versiones nuevas.

## Funciones
- Paquetes ZIP versionados con resolución SemVer de la versión más reciente
- Índice `catalog.json` compilado con caché incremental SHA-256
- Descubrimiento, instalación remota y verificación de actualizaciones en un clic desde el panel Admin
- Formularios de envío y de actualización de versión, más ruta por pull request
- Reglas obligatorias de desarrollo y seguridad para cada plugin enviado

## Inicio rápido
Instala plugins desde **Admin > Plugins > Install New Plugin** en tu instancia NEXUS; ella lee este catálogo. Para publicar, envía el ZIP del plugin por el formulario de envío o por pull request (ver Cómo Desarrollar y Enviar un Plugin abajo).

## Visión General

Repositorio central oficial de distribución y marketplace de plugins de la **NEXUS Intelligence Platform**. Este repositorio es el registro oficial de paquetes ZIP compilados y autónomos: las instancias NEXUS lo consultan para descubrimiento de plugins en un clic, instalaciones remotas, verificación automática de actualizaciones y mejoras directas desde el panel Admin.

### 🚀 Acciones Rápidas & Enlaces Directos

| Acción | Enlace Directo |
|---|---|
| 🧩 **Enviar Nuevo Plugin** | [👉 Abrir Formulario de Envío](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml) |
| 🔄 **Enviar Actualización de Versión** | [👉 Abrir Formulario de Actualización](https://github.com/sr00t3d/nexus-plugins/issues/new?template=update_plugin.yml) |
| 📥 **Abrir un Pull Request** | [👉 Crear Pull Request](https://github.com/sr00t3d/nexus-plugins/compare) |
| 📚 **Wiki para Desarrolladores** | [👉 Acceder a la Wiki](wiki/Home.es.md) |
| 🇬🇧 **English README** | [👉 Read English README](README.md) |
| 🇧🇷 **README em Português** | [👉 Ler README em Português](README.pt-BR.md) |

---

## 🏛️ Arquitectura del Repositorio & Versionado

```
nexus-plugins/
├── {plugin-slug}-{version}.zip   # Paquete ZIP compilado y autónomo para una versión específica
├── catalog.json                  # Catálogo consolidado de alto rendimiento (generado por CI)
├── catalog_cache.json            # Caché de compilación con hash SHA-256 (0ms para archivos sin cambios)
├── .github/
│   ├── workflows/build-catalog.yml  # GitHub Actions para compilación automática
│   ├── pull_request_template.md     # Plantilla y lista de verificación para Pull Requests
│   └── ISSUE_TEMPLATE/
│       ├── submit_plugin.yml        # Formulario interactivo para nuevos plugins
│       ├── update_plugin.yml        # Formulario interactivo para actualizaciones
│       └── config.yml               # Configuración de plantillas
├── scripts/
│   └── build_catalog.py             # Script de compilación incremental con SemVer
├── wiki/                            # Wiki multilingüe completa
├── README.md                        # Documentación en inglés
├── README.pt-BR.md                  # Documentação em português
└── README.es.md                     # Documentación en español
```

---

## ⚡ Compilación Incremental del Catálogo (`catalog.json`)

Para evitar degradación de rendimiento con miles de plugins:
1. **Caché SHA-256:** el script de compilación (`scripts/build_catalog.py`) calcula el hash SHA-256 de cada ZIP contra `catalog_cache.json`. Los paquetes sin cambios se cargan de la caché en **0ms**.
2. **GitHub Action automática:** cuando un nuevo paquete `.zip` se sube o fusiona en `main`, GitHub Actions recompila y commitea el `catalog.json` actualizado.
3. **Fetch único O(1):** NEXUS obtiene el único `catalog.json` vía CDN raw de GitHub en ~50ms y lo cachea localmente en la base de datos por 1 hora.

---

## 📦 Estructura de un Plugin NEXUS (Dentro del ZIP)

Todo plugin enviado como `{slug}-{version}.zip` debe contener una carpeta raíz con la estructura estándar:

```
{plugin-slug}-{version}.zip
└── {plugin-slug}/
    ├── plugin.json         # [Obligatorio] Manifiesto y metadatos (nombre, versión, autor)
    ├── plugin.php          # [Obligatorio] Punto de entrada (registra pestañas, docs, API)
    ├── backend.php         # [Obligatorio] Lógica de negocio y llamadas
    ├── tab.php             # [Obligatorio] Vista Alpine.js con pestaña obligatoria de Configuración
    ├── lang.json           # [Obligatorio] Diccionario multilingüe
    ├── doc.md              # [Obligatorio] Documentación interna
    ├── fastr.json          # [Obligatorio] Comandos de consola Fastr
    ├── icon.svg            # [Obligatorio] Icono vectorial SVG
    ├── install.sql         # [Opcional] Esquema inicial de base de datos
    └── update.sql          # [Opcional] Migraciones incrementales
```

---

## 🛡️ Reglas Obligatorias de Seguridad

1. **❌ Prohibición Absoluta de Datos Falsos:** Si la clave o token no está configurado, devuelva HTTP 401:
   ```json
   { "ok": false, "error": "API Key no configurada. Configure en la pestaña Configuración.", "http_code": 401 }
   ```
2. **⚙️ Pestaña de Configuración Obligatoria:** En `tab.php` con campos tipo `password` (`autocomplete="off"`).
3. **🔒 Sanitización & PDO:** Todas las entradas con `nx_sn_*()` y consultas con sentencias preparadas.
4. **Comandos de Sistema:** Exclusivamente a través de `nx_secure_exec_*()`.

---

## 🚀 Cómo Desarrollar y Enviar un Plugin

1. Desarrolle en un repositorio Git independiente (ej: `github.com/usuario/nexus-mi-plugin`).
2. Empaque la versión en un archivo ZIP limpio: `zip -r mi-plugin-1.0.0.zip mi-plugin/ -x "*.git*" "*.DS_Store*"`.
3. Envíe mediante el [Formulario de Envío](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml) o abriendo un Pull Request.

---

## 🔄 Publicación de Actualizaciones

1. Actualiza el campo `version` en `plugin.json` y `lang.json` dentro de tu plugin.
2. Incluye `update.sql` o `update.php` si se necesitan migraciones de esquema/datos.
3. Empaqueta la nueva versión como `mi-plugin-1.1.0.zip`.
4. Envía mediante el [👉 Formulario de Actualización de Versión](https://github.com/sr00t3d/nexus-plugins/issues/new?template=update_plugin.yml) o [👉 abre un Pull Request](https://github.com/sr00t3d/nexus-plugins/compare).
5. El CI actualiza automáticamente `catalog.json`, y las instancias NEXUS mostrarán el badge ámbar **"Atualização / Update"** para actualizar en un clic.

---

## Referencias

- Repositorio: https://github.com/sr00t3d/nexus-plugins

## Acerca de

NEXUS Plugins es el repositorio central oficial de distribución y marketplace de plugins NEXUS: paquetes ZIP versionados, índice de catálogo compilado y formularios de envío para instalaciones en un clic.

## Temas

`nexus-plugin` `plugin-catalog` `marketplace` `plugin-registry` `distribution` `php`
