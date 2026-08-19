# 05. Integración con la Inteligencia Artificial de NEXUS

Cómo conectar su plugin con el **Intelligence Hub**, **Subagentes Satélites**, **Control de IA** y el servidor **MCP (Model Context Protocol)**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](05-Integrating-NEXUS-AI.md)
- 🇧🇷 [**Português (pt-BR)**](05-Integrando-IA-NEXUS.pt-BR.md)
- 🇪🇸 **Español (es - Actual)**

---

## 🧠 1. Señales de Intelligence Hub (`nx_intel_register_enricher`)

Registre detectores para enriquecer artefactos detectados en tareas (`domain`, `ip`, `email`, `hash`, etc.):

```php
if (function_exists('nx_intel_register_enricher')) {
    nx_intel_register_enricher('mi-plugin', ['domain', 'ip'], function(string $tipo, string $artefacto, array $ctx) {
        $apiKey = (string) DB::getConfig('mi_plugin_api_key', '');
        if ($apiKey === '') return [];

        $senial = [
            'source'   => 'mi-plugin',
            'artifact' => $artefacto,
            'type'     => $tipo,
            'summary'  => 'Reputación OK',
            'severity' => 20,
            'status'   => 'ok',
            'data'     => [],
            'cached'   => false
        ];
        return [$senial];
    });
}
```
