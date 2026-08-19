# 🧩 Repositorio Central de Plugins NEXUS

[![NEXUS Platform](https://img.shields.io/badge/NEXUS-Platform-0052cc.svg)](https://github.com/sr00t3d/nexus)
[![Plugin Standard](https://img.shields.io/badge/Plugin%20Standard-v4.2-emerald.svg)](https://github.com/sr00t3d/nexus)
[![Subir Plugin](https://img.shields.io/badge/Subir%20Plugin-Formulario-indigo.svg)](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Repositorio central oficial de distribución y marketplace de plugins para la plataforma **NEXUS Intelligence Platform**.

Este repositorio actúa como el registro oficial de paquetes compilados y autónomos en formato ZIP. Las instancias de NEXUS en todo el mundo consultan este repositorio para habilitar el descubrimiento de plugins con un solo clic, instalaciones remotas, verificaciones automáticas de actualización y mejoras continuas directamente desde el Panel de Administración.

---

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

## 📄 Licencia

Los plugins deben adoptar licenciamiento de código abierto (MIT, Apache-2.0 o BSD-3-Clause).
