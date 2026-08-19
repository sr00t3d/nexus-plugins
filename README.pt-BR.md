# 🧩 Repositório Central de Plugins NEXUS

[![NEXUS Platform](https://img.shields.io/badge/NEXUS-Platform-0052cc.svg)](https://github.com/sr00t3d/nexus)
[![Plugin Standard](https://img.shields.io/badge/Plugin%20Standard-v4.2-emerald.svg)](https://github.com/sr00t3d/nexus)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Repositório central oficial de distribuição e marketplace de plugins para o **NEXUS Intelligence Platform**.

Este repositório atua como o registro oficial de pacotes compilados e autocontidos em formato ZIP. As instâncias do NEXUS em todo o mundo consultam este repositório para permitir descoberta de plugins com um clique, instalações remotas, verificações automáticas de atualização e upgrades contínuos diretamente pelo Painel de Administração.

---

## 🏛️ Arquitetura do Repositório

Para garantir simplicidade, distribuição limpa e segurança, **este repositório hospeda exclusivamente os arquivos compilados de release em formato ZIP**:

```
nexus-plugins/
├── {plugin-slug}.zip     # Pacote compilado autocontido (contém todos os arquivos, metadados e ícones)
└── README.md             # Documentação do repositório e diretrizes de publicação
```

> **Tudo embutido no ZIP:** Metadados (`plugin.json`), ícones (`icon.svg`), lógica de backend (`plugin.php`, `backend.php`), telas de frontend (`tab.php`) e traduções (`lang.json`) ficam todos empacotados dentro do único arquivo `{plugin-slug}.zip`. O NEXUS inspeciona e extrai as informações automaticamente na descoberta.

---

## 📦 Anatomia de um Plugin NEXUS (Dentro do ZIP)

Todo plugin enviado como `{slug}.zip` deve conter uma estrutura de pasta válida com os seguintes arquivos padrão:

```
{plugin-slug}.zip
└── {plugin-slug}/
    ├── plugin.json         # [Obrigatório] Manifesto e metadados do plugin (nome, slug, versão, autor, website)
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
│  nexus-meu-plugin)      │          │  Arquivo ZIP Limpo)       │          │   Pacote ZIP Compilado) │
└─────────────────────────┘          └───────────────────────────┘          └─────────────────────────┘
```

### Passo 1: Desenvolver em um Repositório Separado
Mantenha o código-fonte do seu plugin em um repositório Git independente (ex: `https://github.com/seu-usuario/nexus-meu-plugin`). Isso mantém seu histórico de Git, CI/CD e issues isolados e organizados.

### Passo 2: Empacotar o Arquivo ZIP
Empacote o diretório do plugin em um arquivo limpo autocontido sem resíduos de desenvolvimento:

```bash
# Acesse o diretório do seu plugin
cd plugins/meu-plugin

# Remova arquivos temporários ou de sistema operacional
find . -name ".DS_Store" -delete
find . -name "__MACOSX" -delete

# Crie o pacote ZIP compilado
cd ..
zip -r meu-plugin.zip meu-plugin/ -x "*.git*" "*.github*" "*node_modules*" "*.DS_Store*" "*tests*"
```

### Passo 3: Fork e Envio para o `nexus-plugins`
1. Faça um Fork de `https://github.com/sr00t3d/nexus-plugins`.
2. Adicione na raiz do repositório apenas o arquivo `meu-plugin.zip`.
3. Faça o commit:
   ```bash
   git commit -m "feat(plugin): add meu-plugin v1.0.0"
   ```
4. Abra um Pull Request contra `sr00t3d/nexus-plugins:main`.
5. Na descrição do PR, informe o link do seu repositório de código-fonte, notas da versão e instruções de teste.

---

## 🔍 Ciclo de Revisão e Aprovação

```
[PR Aberto] ──► [Varredura Automatizada (Semgrep/Lint)] ──► [Auditoria de Segurança Manual] ──► [Merge no Main] ──► [Disponível no Painel]
```

1. **Validação Automatizada:**
   - Inspeção e validação do schema do `plugin.json` contido dentro do arquivo ZIP.
   - Verificação de integridade dos arquivos obrigatórios (`tab.php`, `lang.json`, `doc.md`, `icon.svg`).
   - Auditoria de segurança de queries SQL (`plugin_admin_sql_is_safe`).
2. **Revisão Manual de Segurança:**
   - Conferência da sanitização de entradas e ausência de dados mockados.
   - Auditoria de segurança em conexões externas e proteção de credenciais.
   - Validação da experiência de usuário em Alpine.js + Tailwind CSS de acordo com os padrões visuais do NEXUS.
3. **Disponibilização:**
   - Após o merge, todas as instâncias do NEXUS passam a exibir o plugin em **Admin → Gestão de Plugins → Instalar Novo Plugin → Instalar da Central**.

---

## 🔄 Versionamento e Atualizações Automáticas

O NEXUS utiliza **Versionamento Semântico (SemVer)** (`MAJOR.MINOR.PATCH`):
- `1.0.0` $\rightarrow$ Release inicial.
- `1.0.1` $\rightarrow$ Correções de bugs / patches.
- `1.1.0` $\rightarrow$ Novas funcionalidades ou telas adicionais.
- `2.0.0` $\rightarrow$ Grandes reformulações arquiteturais.

Ao publicar uma atualização:
1. Atualize a chave `version` no `plugin.json` do seu plugin.
2. Forneça `update.sql` / `update.php` caso sejam necessárias migrações de banco ou configuração.
3. Envie o PR com o `{slug}.zip` atualizado.
4. O painel NEXUS compara a versão instalada com a versão do arquivo remoto (`compareVersions()`), exibindo o badge âmbar **"Atualização"** e habilitando a atualização com um clique.

---

## 📄 Licença

Os plugins publicados neste repositório devem adotar licenciamento de código aberto (MIT, Apache-2.0 ou BSD-3-Clause). Consulte os manifestos individuais para termos de serviços de terceiros.
