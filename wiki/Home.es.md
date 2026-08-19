# 🧩 Wiki de Desarrolladores de Plugins NEXUS

Bienvenido a la documentación técnica oficial y guía de desarrollo para la creación, publicación y mantenimiento de plugins para la plataforma **NEXUS Intelligence Platform**.

---

### 🌐 Seleccione el Idioma
- 🇬🇧 [**English (en)**](Home.md)
- 🇧🇷 [**Português (pt-BR)**](Home.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 📚 Índice de Contenidos

| Sección | Descripción | Enlace |
|---|---|---|
| **01. Cómo Enviar un Plugin** | Guía paso a paso de envío mediante Formularios de GitHub y Pull Requests | [Leer Guía →](01-Enviar-Plugin.es.md) |
| **02. Cómo Actualizar un Plugin** | Versionado SemVer, migraciones de base de datos (`update.sql`) y nuevas versiones | [Leer Guía →](02-Actualizar-Plugin.es.md) |
| **03. Plugins Gratuitos vs Premium** | Modelos de licencias, validación de claves API, monetización y cumplimiento | [Leer Guía →](03-Plugins-Gratis-y-Premium.es.md) |
| **04. Guía Técnica de Creación de Plugins** | Anatomía técnica completa: `PluginManager`, PHP backend, Alpine.js frontend, SQL y Seguridad | [Leer Guía →](04-Guia-Tecnico-Creacion-Plugin.es.md) |
| **05. Integración con la IA de NEXUS** | Señales de Intelligence Hub, Subagentes Satélites, Control de IA, MCP y chat | [Leer Guía →](05-Integracion-IA-NEXUS.es.md) |

---

## 🚀 Inicio Rápido para Desarrolladores

Los plugins de NEXUS son paquetes modulares y autónomos. Cada desarrollador mantiene el código fuente en un repositorio Git independiente (ej: `github.com/usuario/nexus-mi-plugin`) y publica los paquetes compilados y versionados (`{slug}-{version}.zip`) en el registro central.

```
┌─────────────────────────┐          ┌───────────────────────────┐          ┌─────────────────────────┐
│ Repositorio Separado    │          │   Workspace Local NEXUS   │          │  sr00t3d/nexus-plugins  │
│ (ej: github.com/user/   │ ───────► │ (Build, Test & Empacar    │ ───────► │  (Pull Request con el   │
│  nexus-mi-plugin)       │          │  Archivo ZIP Limpio)      │          │   {slug}-{version}.zip) │
└─────────────────────────┘          └───────────────────────────┘          └─────────────────────────┘
```

### Reglas Clave de Arquitectura
1. **Cero Datos Falsos/Simulados:** Si las credenciales no están configuradas, retorne HTTP 401 con mensaje explicativo.
2. **Pestaña de Configuración Obligatoria:** Instrucciones claras y campos de contraseña para ingresar credenciales.
3. **Seguridad Estricta:** Sanitización con `nx_sn_*()`, comandos mediante `nx_secure_exec_*()` y PDO con sentencias preparadas.
4. **Multi-Versiones SemVer:** Nomenclatura `{slug}-{version}.zip` preservando versiones históricas.
