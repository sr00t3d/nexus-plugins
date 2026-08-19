# 08. Manifesto do Plugin (`plugin.json`)

O arquivo `plugin.json` é a identidade oficial e o manifesto de metadados de todo plugin NEXUS. Ele é lido durante a descoberta, compilação de catálogo, controle de permissões e renderização no menu.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](08-Plugin-Manifest-Plugin-Json.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](08-Manifiesto-Plugin-Json.es.md)

---

## 📋 1. Esquema Completo do Manifesto

```json
{
  "name": "Cloudflare Turnstile",
  "slug": "cloudflare-turnstile",
  "version": "1.1.0",
  "description": "Proteção inteligente contra bots sem CAPTCHA e widget de verificação interativa Turnstile.",
  "author": "NEXUS Core Team",
  "author_url": "https://github.com/sr00t3d",
  "website": "https://developers.cloudflare.com/turnstile/",
  "category": "Segurança",
  "icon": "icon.svg",
  "icon_lucide": "shield-check",
  "icon_bg": "#f97316",
  "is_core": false,
  "protected": false,
  "legacy_slugs": ["cf-turnstile"]
}
```

---

## 🔑 2. Especificação dos Campos

| Campo | Tipo | Obrigatório? | Descrição |
|---|---|---|---|
| `name` | `string` | **Sim** | Nome visível do plugin em todo o painel (ex: `Cloudflare Turnstile`). |
| `slug` | `string` | **Sim** | Identificador único no sistema (apenas letras minúsculas, números e hífens). |
| `version` | `string` | **Sim** | Versão SemVer (`MAJOR.MINOR.PATCH`, ex: `1.1.0`). |
| `description` | `string` | **Sim** | Descrição clara (1 a 2 frases) explicando a utilidade do plugin. |
| `author` | `string` | **Sim** | Nome do autor ou organização (ex: `Percio Andrade`). |
| `author_url` | `string` | Não | Link para perfil no GitHub ou site do desenvolvedor. |
| `website` | `string` | Não | Link para a documentação ou site do serviço oficial. |
| `category` | `string` | **Sim** | Categoria utilizada nos filtros do painel. |
| `icon` | `string` | Não | Caminho relativo do ícone vetorial (`icon.svg`). |
| `icon_lucide` | `string` | Não | Nome do ícone da biblioteca Lucide (ex: `shield`, `cpu`, `terminal`). |
| `icon_bg` | `string` | Não | Cor de fundo em código hexadecimal (ex: `#0052cc`, `#f97316`). |
| `is_core` | `boolean` | Não | Padrão `false`. Reservado para módulos embutidos do core. |
| `protected` | `boolean` | Não | Padrão `false`. Se `true`, impede desinstalação acidental. |
| `legacy_slugs` | `array` | Não | Lista de slugs legados para compatibilidade com versões antigas. |
