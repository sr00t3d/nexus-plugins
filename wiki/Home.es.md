# 🧩 Wiki de Desarrolladores de Plugins NEXUS

Bienvenido a la documentación técnica oficial y guía de desarrollo para la creación, publicación y mantenimiento de plugins para la plataforma **NEXUS Intelligence Platform**.

---

### 🌐 Seleccione el Idioma
- 🇬🇧 [**English (en)**](Home.md)
- 🇧🇷 [**Português (pt-BR)**](Home.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 📚 Índice Completo de Guías

### 🚀 Publicación & Ecosistema
| Sección | Descripción | Enlace |
|---|---|---|
| **01. Cómo Enviar un Plugin** | Guía paso a paso de envío mediante Formularios de GitHub y Pull Requests | [Leer Guía →](01-Enviar-Plugin.es.md) |
| **02. Cómo Actualizar un Plugin** | Versionado SemVer, migraciones de base de datos (`update.sql`) y nuevas versiones | [Leer Guía →](02-Actualizar-Plugin.es.md) |
| **03. Plugins Gratuitos vs Premium** | Modelos de licencias, validación de claves API, monetización y cumplimiento | [Leer Guía →](03-Plugins-Gratis-y-Premium.es.md) |

### 🛠️ Arquitectura Técnica & Archivos Principales
| Sección | Descripción | Enlace |
|---|---|---|
| **04. Guía Técnica de Creación de Plugins** | Anatomía técnica completa: `PluginManager`, PHP backend, Alpine.js frontend, SQL y Seguridad | [Leer Guía →](04-Guia-Tecnico-Creacion-Plugin.es.md) |
| **05. Integración con la IA de NEXUS** | Señales de Intelligence Hub, Subagentes Satélites, Control de IA, MCP y chat | [Leer Guía →](05-Integracion-IA-NEXUS.es.md) |
| **06. Comandos Rápidos (`fastr.json`)** | Comandos de consola (`/cmd`), autocompletado y acciones rápidas | [Leer Guía →](06-Comandos-Rapidos-Fastr.es.md) |
| **07. Multi-Idioma (`lang.json`)** | Internacionalización (pt_BR, en_US, es_ES) y ayudante `t()` | [Leer Guía →](07-Internacionalizacion-Lang-Json.es.md) |
| **08. Manifiesto (`plugin.json`)** | Esquema del manifiesto: slug, categorías, iconos y permisos | [Leer Guía →](08-Manifiesto-Plugin-Json.es.md) |
| **09. Interfaz Frontend (`tab.php`)** | Componente Alpine.js, pestaña de Configuración obligatoria, nonces CSP | [Leer Guía →](09-Interfaz-Frontend-Tab-Php.es.md) |
| **10. Lógica de Backend (`backend.php`)** | Lógica de negocio, consultas PDO seguras, caché e historial | [Leer Guía →](10-Logica-Backend-Php.es.md) |
| **11. Punto de Entrada (`plugin.php`)** | Inicializador: `registerTab`, `registerDoc`, `registerAction` y enriquecedores | [Leer Guía →](11-Punto-Entrada-Plugin-Php.es.md) |
| **12. Documentación Interna (`doc.md`)** | Manual Markdown para la pestaña de Documentos de NEXUS | [Leer Guía →](12-Documentacion-Interna-Doc-Md.es.md) |
| **13. Iconos y Estándares Visuales** | Especificaciones de iconos SVG (`icon.svg`), iconos Lucide y colores | [Leer Guía →](13-Iconos-y-Estandares-Visuales.es.md) |
| **14. Estándar de README del Plugin** | Formato de README en repositorios de plugins individuales | [Leer Guía →](14-Estandar-Readme-Plugin.es.md) |

### 🔒 Seguridad, Base de Datos & Funciones Avanzadas
| Sección | Descripción | Enlace |
|---|---|---|
| **15. Sanitizadores Nativos & Seguridad** | Sanitización (`nx_sn_*`), ejecución segura (`nx_secure_exec_*`) y anti-XSS | [Leer Guía →](15-Sanitizadores-Nativos-y-Seguridad.es.md) |
| **16. Base de Datos & Migraciones SQL** | Archivos SQL (`install.sql`, `update.sql`) y prefijos de tablas | [Leer Guía →](16-Base-de-Datos-y-Migraciones-SQL.es.md) |
| **17. Control de Acceso y Permisos** | Sistema RBAC y protección de endpoints de administración | [Leer Guía →](17-Control-de-Acceso-y-Permisos.es.md) |
| **18. Tareas Programadas & Cronjobs** | Tareas en segundo plano, workers y despacho asíncrono | [Leer Guía →](18-Tareas-Programadas-y-Cronjobs.es.md) |
