# 18. Tarefas Agendadas & Cronjobs em Segundo Plano

Plugins podem registrar tarefas em segundo plano e cronjobs periódicos para coletas automáticas, atualização de cache e sincronização de dados.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](18-Scheduled-Tasks-And-Cronjobs.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](18-Tareas-Programadas-y-Cronjobs.es.md)

---

## ⏰ 1. Registrando Actions de Cron no `plugin.php`

```php
PluginManager::registerAction('meu_plugin_cron_diario', function() {
    $resultado = meu_plugin_sincronizar_dados();
    api_ok($resultado);
});
```

---

## 🚀 2. Disparo Assíncrono com `nx_secure_exec_bg`

Para tarefas pesadas que não devem travar a requisição HTTP:
```php
$payload = json_encode(['alvo' => $alvo]);
nx_secure_exec_bg(['php', __DIR__ . '/worker.php'], $payload);
```
