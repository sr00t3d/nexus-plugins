# 09. Interfaz Frontend (`tab.php`)

El archivo `tab.php` define la vista renderizada en NEXUS utilizando **Alpine.js v3** y **Tailwind CSS**. Debe incluir obligatoriamente la pestaña de **Configuración**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](09-Frontend-Tab-Php.md)
- 🇧🇷 [**Português (pt-BR)**](09-Interface-Frontend-Tab-Php.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🏗️ 1. Reglas de Interfaz

1. **Pestaña Configuración Obligatoria:** Con campos `type="password" autocomplete="off"`.
2. **Seguridad CSP:** Todas las etiquetas `<script>` deben llevar el atributo `nonce="<?= $csp_nonce ?>"`.
3. **Internacionalización:** Uso del ayudante `t('clave', 'texto por defecto')`.
