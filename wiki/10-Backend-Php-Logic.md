# 10. Backend Logic Architecture (`backend.php`)

The `backend.php` file contains the core business logic, database queries, caching layers, external API calls, and history logging for your plugin.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](10-Logica-Backend-Php.pt-BR.md)
- 🇪🇸 [**Español (es)**](10-Logica-Backend-Php.es.md)

---

## 🏛️ 1. Architecture of `backend.php`

A well-structured `backend.php` includes:
1. **Config Getters & Setters** (stored via `DB::getConfig` / `DB::setConfig`).
2. **Caching Helpers** (stored via dedicated cache tables or serialized transients).
3. **Execution & History Logging** (audit trail in plugin tables).
4. **External API Requests** (using `curl` with proper timeouts and error checking).

---

## 💻 2. Complete Reference Implementation

```php
<?php
defined('NX_LOADED') || die('Acesso direto não permitido.');

/**
 * 1. Configuration & Secret Management
 */
function my_plugin_get_api_key(): string {
    return (string) DB::getConfig('my_plugin_api_key', '');
}

function my_plugin_save_api_key(string $key): bool {
    $clean = nx_sn_string($key, 255);
    DB::setConfig('my_plugin_api_key', $clean);
    return true;
}

/**
 * 2. Caching Layer
 */
function my_plugin_cache_get(string $key) {
    $hash = md5($key);
    $cached = DB::fetch(
        "SELECT cache_data, expires_at FROM nx_my_plugin_cache WHERE cache_key = ? LIMIT 1",
        [$hash]
    );

    if ($cached && strtotime($cached['expires_at']) > time()) {
        return json_decode($cached['cache_data'], true);
    }
    return null;
}

function my_plugin_cache_put(string $key, array $data, int $ttl = 3600): void {
    $hash = md5($key);
    $expires = date('Y-m-d H:i:s', time() + $ttl);
    DB::query(
        "INSERT INTO nx_my_plugin_cache (cache_key, cache_data, expires_at)
         VALUES (?, ?, ?)
         ON DUPLICATE KEY UPDATE cache_data = VALUES(cache_data), expires_at = VALUES(expires_at)",
        [$hash, json_encode($data), $expires]
    );
}

/**
 * 3. External API Client
 */
function my_plugin_query_external_service(string $target): array {
    $apiKey = my_plugin_get_api_key();
    if (empty($apiKey)) {
        return [
            'ok'        => false,
            'error'     => 'API Key não configurada. Configure nas Configurações do plugin.',
            'http_code' => 401
        ];
    }

    $cleanTarget = nx_sn_string($target, 255);

    // Check Cache
    $cached = my_plugin_cache_get($cleanTarget);
    if ($cached !== null) {
        return ['ok' => true, 'data' => $cached, 'cached' => true];
    }

    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, 'https://api.external-service.com/v1/scan?target=' . urlencode($cleanTarget));
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_TIMEOUT, 15);
    curl_setopt($ch, CURLOPT_HTTPHEADER, [
        'Authorization: Bearer ' . $apiKey,
        'Accept: application/json'
    ]);
    
    $res = curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $curlErr = curl_error($ch);
    curl_close($ch);

    if ($curlErr) {
        return ['ok' => false, 'error' => 'Falha na conexão: ' . $curlErr, 'http_code' => 502];
    }

    if ($code !== 200) {
        return ['ok' => false, 'error' => 'Erro na API externa (HTTP ' . $code . ')', 'http_code' => $code];
    }

    $data = json_decode($res, true) ?: [];
    
    // Save to Cache & Log History
    my_plugin_cache_put($cleanTarget, $data, 3600);
    my_plugin_log_history($cleanTarget, $code);

    return ['ok' => true, 'data' => $data, 'cached' => false];
}

/**
 * 4. Audit & History Logging
 */
function my_plugin_log_history(string $target, int $status): void {
    try {
        DB::insert('nx_my_plugin_history', [
            'target'     => $target,
            'status'     => $status,
            'user_id'    => $_SESSION['user_id'] ?? null,
            'created_at' => date('Y-m-d H:i:s')
        ]);
    } catch (Exception $e) {
        error_log('Failed to log plugin history: ' . $e->getMessage());
    }
}
```
