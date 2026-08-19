# 18. Scheduled Tasks & Background Cronjobs

Plugins can register background tasks and recurring scheduled jobs (crons) to perform automated sweeps, cache refreshes, intelligence lookups, and maintenance.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](18-Tarefas-Agendadas-e-Cronjobs.pt-BR.md)
- 🇪🇸 [**Español (es)**](18-Tareas-Programadas-y-Cronjobs.es.md)

---

## ⏰ 1. Registering a Cronjob Action

In `plugin.php`, register an action intended for automated execution:

```php
PluginManager::registerAction('my_plugin_cron_sync', function() {
    // 1. Authenticate via Bearer Token or Cron Secret
    $secret = $_SERVER['HTTP_X_CRON_SECRET'] ?? ($_GET['secret'] ?? '');
    if ($secret !== DB::getConfig('cron_secret_key')) {
        api_err('Acesso não autorizado.', 401);
    }

    // 2. Perform periodic sync
    $result = my_plugin_sync_daily_data();
    api_ok($result);
});
```

---

## 🚀 2. Asynchronous Execution via `nx_secure_exec_bg`

When an action requires prolonged execution without holding the user's browser, spawn a background PHP worker:

```php
function my_plugin_start_async_scan(int $taskId): void {
    $payload = json_encode(['task_id' => $taskId, 'action' => 'full_scan']);
    nx_secure_exec_bg(['php', __DIR__ . '/worker.php'], $payload);
}
```
