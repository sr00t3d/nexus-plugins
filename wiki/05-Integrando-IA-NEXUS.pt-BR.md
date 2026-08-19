# 05. Integrando a IA do NEXUS aos Plugins

Este guia descreve como conectar seu plugin ao ecossistema de **Inteligência Artificial do NEXUS**, incluindo o **Intelligence Hub**, **Subagentes Satélites Autônomos**, **Controle de IA** e o servidor **Model Context Protocol (MCP)**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](05-Integrating-NEXUS-AI.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](05-Integracion-IA-NEXUS.es.md)

---

## 🧠 1. Sinais do Intelligence Hub (`nx_intel_register_enricher`)

O **Intelligence Hub** é o pipeline central de detecção de artefatos do NEXUS. Quando uma tarefa ou comentário é aberto, o NEXUS extrai artefatos (`ip`, `domain`, `email`, `url`, `hash`, `cve`, `cnpj`, `cep`, `_task`, `_text`) e consulta os enrichers registrados.

### Registrando um Enricher no `plugin.php`

```php
// plugin.php

if (function_exists('nx_intel_register_enricher')) {
    nx_intel_register_enricher('meu-plugin', ['domain', 'ip'], function(string $tipo, string $artefato, array $ctx) {
        $apiKey = (string) DB::getConfig('meu_plugin_api_key', '');
        if ($apiKey === '') {
            return []; // Não consulta se desconfigurado!
        }

        // Verifica cache local
        $emCache = meu_plugin_cache_get($artefato);
        if ($emCache !== null) {
            return [$emCache];
        }

        // Executa busca externa de reputação
        $rep = meu_plugin_consultar_reputacao($artefato, $apiKey);
        if (!$rep['ok']) {
            return [];
        }

        // Retorna o sinal padronizado
        $sinal = [
            'source'   => 'meu-plugin',
            'artifact' => $artefato,
            'type'     => $tipo,
            'summary'  => "Reputação: {$rep['score']}/100 · Categoria: {$rep['categoria']}",
            'severity' => (int) $rep['score'], // 0 a 100
            'status'   => 'ok',
            'data'     => $rep['raw'],
            'cached'   => false
        ];

        meu_plugin_cache_put($artefato, $sinal, 3600);
        return [$sinal];
    });
}
```

---

## 🤖 2. Controle de IA & Gestão de Tokens

O NEXUS inclui um motor de monitoramento de cotas de IA (`ai_accounts`). Plugins podem verificar limites de modelos ou debitar créditos de IA:

```javascript
// Consulta saldo de créditos via API REST
const r = await fetch('api.php?action=credits', {
    headers: { 'Authorization': 'Bearer ' + window.API_KEY }
});
const credits = await r.json();

// Consumo de créditos para tarefas pesadas de IA
const r = await fetch('api.php?action=credits_consume', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + window.API_KEY },
    body: JSON.stringify({ amount: 5, reason: 'Análise de Ameaça IA na Tarefa #' + taskId })
});
```

---

## 🛰️ 3. Subagentes Satélites & Execução Autônoma

Os satélites do NEXUS executam LLMs locais sob demanda (ex: `llama-ondemand`) e loops autônomos. Para despachar tarefas:

```php
// backend.php

function meu_plugin_despachar_agente(string $prompt, array $contexto = []): array {
    $payload = [
        'prompt'     => $prompt,
        'context'    => $contexto,
        'created_at' => date('Y-m-d H:i:s')
    ];

    if (function_exists('nx_dispatch_satellite_task')) {
        return nx_dispatch_satellite_task('ai_analysis', $payload);
    }

    return ['ok' => true, 'queued' => true];
}
```

---

## 🔌 4. Exportando Ferramentas do Plugin para o Servidor MCP

O servidor MCP do NEXUS permite que assistentes externos de IA (Claude Code, Google Antigravity, Cursor) executem ações dos plugins via stdio:

```php
PluginManager::registerAction('meu_plugin_mcp_executar', function() {
    $alvo = nx_sn_string($_POST['target'] ?? '', 255);
    $analise = meu_plugin_analisar($alvo);
    api_ok($analise);
});
```
