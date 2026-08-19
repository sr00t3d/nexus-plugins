# 15. Sanitizadores Nativos & Seguridad (`nx_sn_*` y `nx_secure_exec_*`)

Guía completa de sanitizadores y funciones de ejecución segura en NEXUS.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](15-Native-Sanitizers-And-Security-Helpers.md)
- 🇧🇷 [**Português (pt-BR)**](15-Sanitizadores-Nativos-e-Seguranca.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🛡️ 1. Sanitización de Entradas (`nx_sn_*`)

* `nx_sn_string($str, $maxLen)`: Sanitiza texto plano y recorta longitud.
* `nx_sn_int($val, $min, $max)`: Convierte a entero validando rangos.
* `nx_sn_email($email)`: Valida y normaliza correos electrónicos.
* `nx_sn_url($url)`: Valida URLs exigiendo `http://` o `https://`.
* `nx_sn_domain($domain)`: Valida nombres de dominio FQDN.
* `nx_sn_ip($ip)`: Valida direcciones IPv4/IPv6.
* `nx_sn_path($path, $allowedDir)`: Protección contra ataques de path traversal.
* `nx_sn_html($html)`: Filtro robusto anti-XSS.

---

## ⚡ 2. Ejecución Segura (`nx_secure_exec_*`)

* `nx_secure_exec(array $cmd)`: Ejecuta proceso y retorna la salida (string).
* `nx_secure_exec_status(array $cmd, null, null, &$salida)`: Retorna código de salida entero (`0` = OK).
* `nx_secure_exec_bg(array $cmd, $stdin)`: Ejecuta proceso en segundo plano de forma asíncrona.
