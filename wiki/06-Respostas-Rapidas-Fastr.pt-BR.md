# 06. Respostas Rápidas & Comandos Slash (`fastr.json`)

O NEXUS inclui o motor **Fastr**, um sistema de comandos slash estilo terminal que permite aos usuários disparar ações de plugins diretamente dos comentários das tarefas, modais e barra de comandos global (ex: `/virustotal 8.8.8.8` ou `/docker restart container_1`).

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](06-Fastr-Slash-Commands.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](06-Comandos-Rapidos-Fastr.es.md)

---

## 📋 1. Esquema do `fastr.json`

Todo plugin que fornece comandos de barra deve incluir o arquivo `fastr.json` em seu diretório raiz:

```json
{
  "commands": [
    {
      "command": "/turnstile-verify",
      "description": "Verifica um token de resposta Turnstile junto ao Cloudflare",
      "action": "cloudflare_turnstile_verify",
      "arg_required": true,
      "arg_name": "Token de Resposta",
      "arg_key": "token",
      "pass_task_id": false,
      "static_params": {},
      "arg_suggest_action": "cloudflare_turnstile_recent_tokens",
      "arg_suggest_params": {}
    }
  ]
}
```

### Definição dos Campos

| Campo | Tipo | Descrição |
|---|---|---|
| `command` | `string` | Nome do comando iniciando com `/` (ex: `/shodan`, `/nmap`). |
| `description` | `string` | Breve explicação exibida no menu de autocomplete. |
| `action` | `string` | Nome da action REST registrada no `plugin.php` via `PluginManager::registerAction()`. |
| `arg_required` | `boolean` | `true` se o comando exige um argumento obrigatório (ex: IP ou Domínio). |
| `arg_name` | `string` | Rótulo amigável exibido no prompt interativo. |
| `arg_key` | `string` | Chave do parâmetro enviada no payload (ex: `token`, `target`, `domain`). |
| `pass_task_id` | `boolean` | Se `true`, o NEXUS envia automaticamente o `task_id` da tarefa atual. |
| `static_params` | `object` | Parâmetros fixos enviados sempre na requisição. |
| `arg_suggest_action` | `string` | *(Opcional)* Action da API para autocompletar sugestões enquanto o usuário digita. |

---

## 🔄 2. Implementando o Handler no `plugin.php`

Para comandos executados dentro de comentários de tarefas, retorne um Markdown claro e estruturado:

```php
// plugin.php

PluginManager::registerAction('cloudflare_turnstile_verify', function() {
    $token = nx_sn_string($_POST['token'] ?? ($_GET['token'] ?? ''), 1024);
    if (empty($token)) {
        api_err('Token de verificação obrigatório.', 400);
    }

    $res = cloudflare_turnstile_validate($token);
    if ($res['ok']) {
        $md = "### 🛡️ Verificação Cloudflare Turnstile\n";
        $md .= "- **Status:** ✅ Válido\n";
        $md .= "- **Data:** " . date('Y-m-d H:i:s') . "\n";
        $md .= "- **Hostname:** `" . htmlspecialchars($res['hostname'] ?? 'N/A') . "`\n";
        api_ok(['markdown' => $md, 'data' => $res]);
    } else {
        api_err($res['error'] ?? 'Falha na verificação', 400);
    }
});
```
