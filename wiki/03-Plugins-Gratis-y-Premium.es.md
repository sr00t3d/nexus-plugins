# 03. Plugins Gratuitos vs Premium en NEXUS

Modelos de licenciamiento, monetización y validación de credenciales en el ecosistema NEXUS.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](03-Free-vs-Premium-Plugins.md)
- 🇧🇷 [**Português (pt-BR)**](03-Plugins-Gratis-e-Premium.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🏛️ 1. Modelos Disponibles

* 🟢 **Gratuito / Código Abierto:** Herramientas 100% comunitarias (MIT, Apache).
* 🟡 **Freemium:** Funciones básicas libres; funciones avanzadas requieren clave de API del proveedor externo.
* 🟣 **Comercial / Premium:** Extensiones con verificación remota de licencia/suscripción.

---

## 🛡️ 2. Reglas Obligatorias

1. **Cero Datos Falsos:** Si la clave o licencia no está configurada, retorne HTTP 401:
   ```json
   { "ok": false, "error": "Clave no configurada. Configure en la pestaña Configuración.", "http_code": 401 }
   ```
2. **Pestaña Configuración en `tab.php`:** Con campos tipo `password` (`autocomplete="off"`), pasos claros y botón de guardado.
