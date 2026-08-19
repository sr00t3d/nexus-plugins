# 10. Lógica de Backend (`backend.php`)

El archivo `backend.php` implementa las funciones de negocio, consultas de base de datos (`DB`), caché y peticiones a APIs externas.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](10-Backend-Php-Logic.md)
- 🇧🇷 [**Português (pt-BR)**](10-Logica-Backend-Php.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🏛️ 1. Estándares Principales

1. **Persistencia mediante `DB`:** Consultas seguras con sentencias preparadas y sanitización.
2. **Caché:** Guardar respuestas con tiempo de expiración (TTL).
3. **Manejo de Respuestas:** Código HTTP 401 si no hay credenciales configuradas.
