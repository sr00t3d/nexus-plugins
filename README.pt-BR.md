[![NEXUS Platform](https://img.shields.io/badge/NEXUS-Platform-0052cc.svg)](https://github.com/sr00t3d/nexus) [![Plugin Standard](https://img.shields.io/badge/Plugin%20Standard-v4.2-emerald.svg)](https://github.com/sr00t3d/nexus) [![Submit Plugin](https://img.shields.io/badge/Submit%20Plugin-Form-indigo.svg)](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml) [![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) **Idiomas:** [English](README.md) | **Português** | [Español](README.es.md)

# NEXUS Plugins

O catálogo oficial onde instâncias NEXUS descobrem, instalam e atualizam plugins em um clique, e onde desenvolvedores enviam plugins e versões novas.

## Recursos
- Pacotes ZIP versionados com resolução SemVer da versão mais recente
- Índice `catalog.json` compilado com cache incremental SHA-256
- Descoberta, instalação remota e checagem de atualização em um clique pelo painel Admin
- Formulários de envio e de atualização de versão, mais rota por pull request
- Regras obrigatórias de desenvolvimento e segurança para todo plugin enviado

## Início rápido
Instale plugins em **Admin > Plugins > Install New Plugin** na sua instância NEXUS; ela lê este catálogo. Para publicar, envie o ZIP do plugin pelo formulário de envio ou por pull request (veja Como Desenvolver e Enviar um Plugin abaixo).

## Visão Geral

Repositório central oficial de distribuição e marketplace de plugins da **NEXUS Intelligence Platform**. Este repositório é o registro oficial de pacotes ZIP compilados e autossuficientes: instâncias NEXUS o consultam para descoberta de plugins em um clique, instalações remotas, checagem automática de atualizações e upgrades direto pelo painel Admin.

### 🚀 Ações Rápidas & Submissões

| Ação | Link Direto |
|---|---|
| 🧩 **Submeter Novo Plugin** | [👉 Abrir Formulário de Submissão](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml) |
| 🔄 **Submeter Atualização de Versão** | [👉 Abrir Formulário de Atualização](https://github.com/sr00t3d/nexus-plugins/issues/new?template=update_plugin.yml) |
| 📥 **Abrir um Pull Request** | [👉 Criar Pull Request](https://github.com/sr00t3d/nexus-plugins/compare) |
| 📖 **English Documentation** | [👉 Read English README](README.md) |

---

## 🏛️ Arquitetura do Repositório & Versionamento

Para garantir distribuição limpa, retenção de histórico de versões e consultas de catálogo instantâneas, **este repositório hospeda arquivos ZIP compilados com versionamento semântico**:

```
nexus-plugins/
├── {plugin-slug}-{version}.zip   # Pacote ZIP compilado e autocontido de uma versão específica
├── catalog.json                  # Catálogo consolidado de alta performance (gerado via CI)
├── catalog_cache.json            # Cache de compilação com hash SHA-256 (0ms para arquivos inalterados)
├── .github/
│   ├── workflows/build-catalog.yml  # GitHub Actions para compilação automática
│   ├── pull_request_template.md     # Formulário e checklist obrigatório para Pull Requests
│   └── ISSUE_TEMPLATE/
│       ├── submit_plugin.yml        # Formulário interativo para novos plugins
│       ├── update_plugin.yml        # Formulário interativo para novas versões
│       └── config.yml               # Configuração dos templates de issue
├── scripts/
│   └── build_catalog.py             # Script de compilação incremental com ordenação SemVer
├── README.md                        # Documentação em inglês
└── README.pt-BR.md                  # Documentação em português
```

### 📦 Convenção de Pacotes Multi-Versão (Padrão WordPress)

Os arquivos devem seguir o padrão `{slug}-{versao}.zip`:
* `sample-tool-1.0.0.zip` (Versão inicial)
* `sample-tool-1.1.0.zip` (Atualização com novas funcionalidades)
* `sample-tool-2.0.0.zip` (Versão com alterações estruturais)

> **Resolução Automática de Versões:** O compilador de catálogo analisa todos os pacotes, agrupa-os por `slug` e aplica a ordenação **SemVer**. A versão mais alta é automaticamente eleita como o alvo padrão de instalação/atualização na Central do NEXUS, enquanto as versões anteriores permanecem preservadas para histórico ou rollback.

---

## ⚡ Compilação Incremental do Catálogo (`catalog.json`)

Para evitar lentidão mesmo com milhares de plugins:
1. **Cache SHA-256:** O script de compilação (`scripts/build_catalog.py`) compara o hash de cada ZIP com `catalog_cache.json`. Arquivos que não foram alterados são lidos do cache em **0ms**.
2. **Automação via GitHub Actions:** Toda vez que um arquivo `.zip` é enviado para o branch `main`, o GitHub Actions regera e publica o `catalog.json` de forma transparente.
3. **Requisição Única O(1):** O painel NEXUS faz apenas **1 única requisição** via CDN ao `catalog.json` em ~50ms, mantendo cache local no banco por 1 hora.

---

## 📦 Anatomia de um Plugin NEXUS (Dentro do ZIP)

Todo plugin enviado como `{slug}-{version}.zip` deve conter uma estrutura de pasta padrão com os seguintes arquivos:

```
{plugin-slug}-{version}.zip
└── {plugin-slug}/
    ├── plugin.json         # [Obrigatório] Manifesto e metadados (nome, slug, versão, autor, website)
    ├── plugin.php          # [Obrigatório] Entry point (registra aba, docs, actions de API e enrichers)
    ├── backend.php         # [Obrigatório] Lógica de negócio, chamadas de API e métodos de DB
    ├── tab.php             # [Obrigatório] Interface Alpine.js com aba obrigatória de Configurações
    ├── lang.json           # [Obrigatório] Dicionário multi-idioma (pt_BR e en_US)
    ├── doc.md              # [Obrigatório] Documentação interna em Markdown
    ├── fastr.json          # [Obrigatório] Definições de comandos slash do terminal Fastr
    ├── icon.svg            # [Obrigatório] Ícone vetorial SVG
    ├── README.md           # [Obrigatório] Documentação técnica em inglês
    ├── README.pt-BR.md     # [Obrigatório] Documentação técnica em português
    ├── install.sql         # [Opcional] Schema inicial do banco (CREATE TABLE IF NOT EXISTS)
    ├── update.sql          # [Opcional] Schema de migração incremental (ALTER TABLE, CREATE INDEX)
    └── uninstall.sql       # [Opcional] Queries de limpeza na desinstalação
```

### Esquema do Manifesto (`plugin.json`)

```json
{
  "name": "Cloudflare Turnstile",
  "slug": "cloudflare-turnstile",
  "version": "1.1.0",
  "description": "Proteção inteligente contra bots sem CAPTCHA e widget de verificação interativa Turnstile.",
  "author": "NEXUS Core Team",
  "author_url": "https://github.com/sr00t3d",
  "website": "https://developers.cloudflare.com/turnstile/",
  "category": "Security",
  "icon": "icon.svg",
  "is_core": false
}
```

---

## 🛡️ Regras Obrigatórias de Desenvolvimento e Segurança

Todos os plugins enviados para este repositório passam por auditoria de segurança automatizada e manual. Violações resultarão em rejeição do Pull Request.

### 1. ❌ Proibição Absoluta de Dados Mockados / Falsos
- **NUNCA** retornar arrays estáticos fictícios, gráficos simulados de demonstração ou dados falsos quando credenciais não estiverem configuradas.
- Sem API Key ou serviço configurado, as actions de API devem retornar:
  ```json
  {
    "ok": false,
    "error": "API Key não configurada. Configure nas Configurações do plugin.",
    "http_code": 401
  }
  ```
- Enrichers do Intelligence Hub devem retornar imediatamente `[]` quando não houver API Key (`if ($apiKey === '') return [];`).

### 2. ⚙️ Aba "Configurações" Obrigatória no Frontend
Todo plugin que necessita de credenciais externas ou parâmetros deve possuir uma sub-aba dedicada de **Configurações** em `tab.php`:
1. **Bloco de Instruções:** Passo a passo com links diretos para o console do desenvolvedor do provedor e requisitos de plano.
2. **Campos de Senha:** Campos de chave/token com `type="password" autocomplete="off"`.
3. **Ação de Salvar:** Salva via `{plugin}_settings_save` com feedback inline de sucesso/erro.
4. **Badge de Status no Header:** Indicador interativo exibindo status da conexão e redirecionando para Configurações quando desconectado.

### 3. 🔒 Sanitização, Segurança de Banco e Execução
- **Sanitização de Entrada:** Sanitizar todos os parâmetros recebidos com helpers `nx_sn_*()` (`nx_sn_string`, `nx_sn_int`, `nx_sn_email`, etc.).
- **Prepared Statements:** Todas as consultas ao banco de dados devem utilizar `DB::fetch()`, `DB::fetchAll()`, `DB::insert()`, `DB::update()`, ou prepared statements do PDO. Concatenação dinâmica de strings em SQL é estritamente proibida.
- **Execução de Comandos de Sistema:** Comandos shell devem utilizar exclusivamente helpers `nx_secure_exec_*()`. O uso direto de `shell_exec()`, `exec()`, `passthru()` ou `system()` é proibido.
- **Nonce de CSP:** Todas as tags `<script>` no `tab.php` devem incluir o atributo nonce:
  ```php
  <script nonce="<?= htmlspecialchars($csp_nonce ?? ($GLOBALS['csp_nonce'] ?? ''), ENT_QUOTES, 'UTF-8') ?>">
  ```
- **Mascaramento de Segredos:** Chaves de API e tokens devem ser sempre mascarados (`••••••••`) antes de serem retornados ao frontend ou gravados em logs.

---

## 🚀 Como Desenvolver e Enviar um Plugin

```
┌─────────────────────────┐          ┌───────────────────────────┐          ┌─────────────────────────┐
│ Repositório Separado    │          │   Workspace Local NEXUS   │          │  sr00t3d/nexus-plugins  │
│ (ex: github.com/user/   │ ───────► │ (Build, Teste & Empacotar │ ───────► │  (Pull Request com o    │
│  nexus-meu-plugin)      │          │  Arquivo ZIP Limpo)       │          │   {slug}-{versao}.zip)  │
└─────────────────────────┘          └───────────────────────────┘          └─────────────────────────┘
```

### Passo 1: Desenvolver em um Repositório Separado
Mantenha o código-fonte do seu plugin em um repositório Git independente (ex: `https://github.com/seu-usuario/nexus-meu-plugin`). Isso mantém seu histórico de Git, CI/CD e issues isolados e organizados.

### Passo 2: Empacotar o Arquivo ZIP Versionado
Empacote o diretório do plugin em um arquivo limpo autocontido:

```bash
# Acesse o diretório do seu plugin
cd plugins/meu-plugin

# Remova arquivos temporários ou de sistema operacional
find . -name ".DS_Store" -delete
find . -name "__MACOSX" -delete

# Crie o pacote ZIP compilado com a versão
cd ..
zip -r meu-plugin-1.0.0.zip meu-plugin/ -x "*.git*" "*.github*" "*node_modules*" "*.DS_Store*" "*tests*"
```

### Passo 3: Submeter via Formulário ou Pull Request no GitHub
1. **Formulário de Issue:** Submeta via [👉 Formulário de Submissão de Plugin](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml) informando os links e metadados.
2. **Pull Request:** Faça um Fork de `https://github.com/sr00t3d/nexus-plugins`, adicione `meu-plugin-1.0.0.zip` na raiz e [👉 Abra um Pull Request](https://github.com/sr00t3d/nexus-plugins/compare).
3. Preencha o checklist pré-configurado no template do PR.

---

## 🔄 Publicação de Atualizações

1. Incremente a versão em `plugin.json` e `lang.json` dentro do seu repositório de código-fonte.
2. Forneça `update.sql` ou `update.php` caso sejam necessárias migrações de banco.
3. Empacote a nova versão como `meu-plugin-1.1.0.zip`.
4. Submeta via [👉 Formulário de Atualização de Versão](https://github.com/sr00t3d/nexus-plugins/issues/new?template=update_plugin.yml) ou [👉 Abra um Pull Request](https://github.com/sr00t3d/nexus-plugins/compare).
5. O CI atualizará automaticamente o `catalog.json`, e as instâncias do NEXUS passarão a exibir o badge âmbar **"Atualização"** com botão para upgrade em 1 clique.

---

## Referências

- Repositório: https://github.com/sr00t3d/nexus-plugins

## Sobre

O NEXUS Plugins é o repositório central oficial de distribuição e marketplace de plugins NEXUS: pacotes ZIP versionados, índice de catálogo compilado e formulários de envio alimentando instalações em um clique.

## Tópicos

`nexus-plugin` `plugin-catalog` `marketplace` `plugin-registry` `distribution` `php`
