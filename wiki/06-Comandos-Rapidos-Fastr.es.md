# 06. Respuestas Rápidas & Comandos Slash (`fastr.json`)

NEXUS incluye el motor **Fastr**, un sistema de comandos de barra tipo terminal que permite a los usuarios ejecutar acciones de plugins directamente desde comentarios, modales y la consola global (ej: `/virustotal 8.8.8.8`).

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](06-Fastr-Slash-Commands.md)
- 🇧🇷 [**Português (pt-BR)**](06-Respostas-Rapidas-Fastr.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 📋 1. Esquema de `fastr.json`

```json
{
  "commands": [
    {
      "command": "/turnstile-verify",
      "description": "Verifica un token de respuesta Turnstile en Cloudflare",
      "action": "cloudflare_turnstile_verify",
      "arg_required": true,
      "arg_name": "Token de Respuesta",
      "arg_key": "token",
      "pass_task_id": false,
      "static_params": {},
      "arg_suggest_action": "cloudflare_turnstile_recent_tokens",
      "arg_suggest_params": {}
    }
  ]
}
```
