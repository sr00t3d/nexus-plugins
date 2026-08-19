# 01. Cómo Enviar un Plugin a NEXUS

Esta guía le guiará a través del desarrollo, empaquetado y publicación de un nuevo plugin en el **Repositorio Central de NEXUS**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](01-Submitting-a-Plugin.md)
- 🇧🇷 [**Português (pt-BR)**](01-Submeter-Plugin.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🛠️ Paso 1: Desarrollar en un Repositorio Independiente

Mantenga su código fuente en un repositorio Git separado (ej: `https://github.com/su-usuario/nexus-mi-plugin`).

Dentro de su entorno local de NEXUS, desarrolle el plugin en:
```
plugins/{plugin-slug}/
├── plugin.json         # Manifiesto y metadatos
├── plugin.php          # Hooks y punto de entrada
├── backend.php         # Lógica de backend
├── tab.php             # Vista Alpine.js
├── lang.json           # Diccionario pt_BR, en_US y es_ES
├── doc.md              # Documentación interna
├── fastr.json          # Comandos de consola terminal
├── icon.svg            # Icono vectorial SVG
└── install.sql         # Esquema inicial de base de datos (si aplica)
```

---

## 📦 Paso 2: Generar el Paquete ZIP Compilado

Empaque el plugin en un archivo limpio y autónomo siguiendo el estándar `{slug}-{version}.zip`:

```bash
cd plugins/mi-plugin

find . -name ".DS_Store" -delete
find . -name "__MACOSX" -delete

cd ..
zip -r mi-plugin-1.0.0.zip mi-plugin/ -x "*.git*" "*.github*" "*node_modules*" "*.DS_Store*" "*tests*"
```

---

## 🚀 Paso 3: Métodos de Envío

### Opción A: Formulario de Issue en GitHub (Recomendado)
1. Ingrese a [**Issues → New Issue → 🧩 Submeter Novo Plugin**](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml).
2. Complete los campos con los datos de su plugin y confirme el checklist de seguridad.

### Opción B: Pull Request Directo
1. Haga un Fork de [**github.com/sr00t3d/nexus-plugins**](https://github.com/sr00t3d/nexus-plugins).
2. Agregue el archivo `mi-plugin-1.0.0.zip` en la raíz del repositorio.
3. Cree un Pull Request contra la rama `main` y complete el checklist.
