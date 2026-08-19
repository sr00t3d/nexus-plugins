# 11. Ponto de Entrada do Plugin (`plugin.php`)

O arquivo `plugin.php` é o inicializador mestre do plugin. Ele é executado pelo Core do NEXUS para registrar a interface gráfica, documentações, endpoints de API e provedores de inteligência.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](11-Plugin-Php-Entry-Point.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](11-Punto-Entrada-Plugin-Php.es.md)

---

## 📋 1. Métodos Principais de Registro

* `PluginManager::registerTab($slug, $titulo, $viewPath, $icone)`: Registra a aba no menu do painel.
* `PluginManager::registerDoc($slug, $titulo, $docPath, $icone)`: Registra o manual do plugin no Docs do NEXUS.
* `PluginManager::registerAction($actionName, $callback)`: Registra endpoint na API REST (`api.php?action=...`).
* `nx_intel_register_enricher($slug, $tipos, $callback)`: Conecta o plugin ao pipeline do Intelligence Hub.
