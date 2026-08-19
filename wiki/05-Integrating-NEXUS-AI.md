# 05. Integrating NEXUS AI into Plugins

This guide explains how to connect your plugin to the **NEXUS AI Ecosystem**, including the **Intelligence Hub**, **Satellite Autonomous Subagents**, **IA Control**, and the **Model Context Protocol (MCP)** server.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](05-Integrando-IA-NEXUS.pt-BR.md)
- 🇪🇸 [**Español (es)**](05-Integracion-IA-NEXUS.es.md)

---

## 🧠 1. Intelligence Hub Signals (`nx_intel_register_enricher`)

The **Intelligence Hub** is NEXUS's central signal detection pipeline. When a task or comment is viewed, NEXUS scans the text for artifacts (`ip`, `domain`, `email`, `url`, `hash`, `cve`, `cnpj`, `cep`, `_task`, `_text`) and queries registered plugin enrichers.

### Registering an Enricher in `plugin.php`

```php
// plugin.php

if (function_exists('nx_intel_register_enricher')) {
    nx_intel_register_enricher('my-plugin', ['domain', 'ip'], function(string $type, string $artifact, array $ctx) {
        $apiKey = (string) DB::getConfig('my_plugin_api_key', '');
        if ($apiKey === '') {
            return []; // Do not query if unconfigured!
        }

        // Check local cache
        $cached = my_plugin_cache_get($artifact);
        if ($cached !== null) {
            return [$cached];
        }

        // Fetch live intelligence signal
        $rep = my_plugin_query_reputation($artifact, $apiKey);
        if (!$rep['ok']) {
            return [];
        }

        // Return standardized signal
        $signal = [
            'source'   => 'my-plugin',
            'artifact' => $artifact,
            'type'     => $type,
            'summary'  => "Reputação: {$rep['score']}/100 · Categoria: {$rep['category']}",
            'severity' => (int) $rep['score'], // 0 - 100
            'status'   => 'ok',
            'data'     => $rep['raw'],
            'cached'   => false
        ];

        my_plugin_cache_put($artifact, $signal, 3600);
        return [$signal];
    });
}
```

---

## 🤖 2. IA Control & Model Token Management

NEXUS includes an AI quota tracking engine (`ai_accounts`). Plugins can query available model quotas or track credit usage:

```php
// Query AI credits via REST API
$r = await fetch('api.php?action=credits', {
    headers: { 'Authorization': 'Bearer ' + window.API_KEY }
});
const credits = await r.json();

// Consume AI credits for high-compute tasks
const r = await fetch('api.php?action=credits_consume', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + window.API_KEY },
    body: JSON.stringify({ amount: 5, reason: 'AI Threat Analysis on Task #' + taskId })
});
```

---

## 🛰️ 3. Satellite Subagents & Autonomous Execution

NEXUS satellites execute on-demand local LLMs (e.g. `llama-ondemand`) and subagent loops. To dispatch tasks to subagents:

```php
// backend.php

function my_plugin_dispatch_agent(string $prompt, array $context = []): array {
    $payload = [
        'prompt'     => $prompt,
        'context'    => $context,
        'created_at' => date('Y-m-d H:i:s')
    ];

    // Dispatch webhook / satellite task
    if (function_exists('nx_dispatch_satellite_task')) {
        return nx_dispatch_satellite_task('ai_analysis', $payload);
    }

    return ['ok' => true, 'queued' => true];
}
```

---

## 🔌 4. Exposing Plugin Tools to MCP (Model Context Protocol)

The NEXUS MCP Server allows external AI assistants (Claude Code, Google Antigravity, Cursor) to interact with NEXUS plugins over stdio.

To expose plugin functions to MCP, register a standardized tool endpoint in `api.php` or `plugin.php`:

```php
PluginManager::registerAction('my_plugin_mcp_execute', function() {
    $target = nx_sn_string($_POST['target'] ?? '', 255);
    $analysis = my_plugin_analyze($target);
    api_ok($analysis);
});
```

Tools registered in the MCP server can be called directly by AI models:
```json
{
  "name": "nexus_my_plugin_scan",
  "description": "Scans an artifact using My Plugin intelligence engine.",
  "parameters": {
    "type": "object",
    "properties": {
      "target": { "type": "string", "description": "IP, Domain or Hash" }
    },
    "required": ["target"]
  }
}
```

---

## 💬 5. Pixel Office Presence & AI Chat Events

To integrate with the Pixel Office real-time agent feed:

```javascript
// Send a message to the AI agent chat
await fetch('api.php?action=ia_chat_send', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + window.API_KEY },
    body: JSON.stringify({
        author: 'my-plugin-bot',
        display_name: 'Threat Scanner Bot',
        message: '🚨 High severity threat detected on target ' + target
    })
});
```
