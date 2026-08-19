# 06. Fast Responses & Slash Commands (`fastr.json`)

NEXUS includes **Fastr**, a terminal-style slash command engine that allows users to trigger plugin actions directly from task comments, modals, and the global command palette (e.g. `/virustotal 8.8.8.8` or `/docker restart container_1`).

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](06-Respostas-Rapidas-Fastr.pt-BR.md)
- 🇪🇸 [**Español (es)**](06-Comandos-Rapidos-Fastr.es.md)

---

## 📋 1. `fastr.json` Schema

Every plugin that provides slash commands must include a `fastr.json` file in its root directory:

```json
{
  "commands": [
    {
      "command": "/turnstile-verify",
      "description": "Verifies a Turnstile response token against Cloudflare",
      "action": "cloudflare_turnstile_verify",
      "arg_required": true,
      "arg_name": "Response Token",
      "arg_key": "token",
      "pass_task_id": false,
      "static_params": {},
      "arg_suggest_action": "cloudflare_turnstile_recent_tokens",
      "arg_suggest_params": {}
    }
  ]
}
```

### Field Definitions

| Field | Type | Description |
|---|---|---|
| `command` | `string` | The slash command name starting with `/` (e.g., `/shodan`, `/nmap`). |
| `description` | `string` | Short explanation displayed in the auto-complete dropdown. |
| `action` | `string` | The REST API action name registered in `plugin.php` via `PluginManager::registerAction()`. |
| `arg_required` | `boolean` | `true` if the command requires an argument (e.g. an IP or Domain). |
| `arg_name` | `string` | User-friendly label displayed in the inline command prompt. |
| `arg_key` | `string` | The parameter key sent in the request payload (e.g., `token`, `target`, `domain`). |
| `pass_task_id` | `boolean` | If `true`, NEXUS automatically appends `task_id` of the current task to the payload. |
| `static_params` | `object` | Key-value pairs permanently passed to the API action. |
| `arg_suggest_action` | `string` | *(Optional)* An API action that returns live autocomplete suggestions as the user types. |

---

## 🔄 2. Implementing the API Handler in `plugin.php`

The action specified in `action` must be registered in `plugin.php`. For slash commands executed in task comments, return clean, structured Markdown:

```php
// plugin.php

PluginManager::registerAction('cloudflare_turnstile_verify', function() {
    $token = nx_sn_string($_POST['token'] ?? ($_GET['token'] ?? ''), 1024);
    if (empty($token)) {
        api_err('Token de verificação obrigatório.', 400);
    }

    $res = cloudflare_turnstile_validate($token);
    if ($res['ok']) {
        // Return structured markdown output for the comment
        $md = "### 🛡️ Cloudflare Turnstile Verification\n";
        $md .= "- **Status:** ✅ Valid\n";
        $md .= "- **Timestamp:** " . date('Y-m-d H:i:s') . "\n";
        $md .= "- **Hostname:** `" . htmlspecialchars($res['hostname'] ?? 'N/A') . "`\n";
        api_ok(['markdown' => $md, 'data' => $res]);
    } else {
        api_err($res['error'] ?? 'Falha na verificação', 400);
    }
});
```

---

## 💡 3. Autocomplete Suggestions (`arg_suggest_action`)

If your command accepts dynamic entities (like active Docker containers, task IDs, or predefined domains), implement an autocomplete endpoint:

```php
PluginManager::registerAction('docker_suggest_containers', function() {
    $containers = docker_api_list_running();
    $items = [];
    foreach ($containers as $c) {
        $items[] = [
            'value'    => $c['id'],
            'label'    => $c['name'],
            'subtitle' => $c['image'] . ' · ' . $c['status'],
            'kind'     => 'container'
        ];
    }
    api_ok(['items' => $items]);
});
```
