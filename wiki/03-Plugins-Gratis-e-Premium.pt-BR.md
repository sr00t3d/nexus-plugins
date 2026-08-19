# 03. Plugins Grátis vs Premium no NEXUS

Este guia descreve modelos de licenciamento, estratégias de monetização, gestão de credenciais e os padrões de qualidade obrigatórios para plugins **Grátis**, **Freemium** e **Comerciais / Premium** no ecossistema NEXUS.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](03-Free-vs-Premium-Plugins.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](03-Plugins-Gratis-y-Premium.es.md)

---

## 🏛️ 1. Modelos Suportados

| Modelo | Descrição | Como Funciona no NEXUS |
|---|---|---|
| 🟢 **Grátis / Open Source** | Ferramentas comunitárias 100% gratuitas | Instalação livre, código aberto (MIT, Apache-2.0, GPL). |
| 🟡 **Freemium / Nível de API** | Funcionalidades básicas livres; recursos avançados exigem API Key do provedor | Instalação gratuita; o usuário insere sua chave da API de terceiros na aba Configurações (ex: Shodan, VirusTotal, Similarweb). |
| 🟣 **Comercial / Premium** | Extensões proprietárias com validação remota de licença | Exige uma chave de licença válida ou plano ativo para liberação de recursos. |

---

## 🔑 2. Implementando Validação de Licenças e API Keys

Seja para integrar uma API de terceiros (Freemium) ou validar uma assinatura comercial (Premium), utilize o padrão oficial do NEXUS:

### Passo 1: Persistência Segura no Banco de Dados
Sempre armazene credenciais via `nx_config` ou tabelas dedicadas:

```php
// backend.php

function meu_plugin_obter_chave(): string {
    return (string) DB::getConfig('meu_plugin_api_key', '');
}

function meu_plugin_salvar_chave(string $chave): bool {
    $sanitizado = nx_sn_string($chave, 255);
    DB::setConfig('meu_plugin_api_key', $sanitizado);
    return true;
}
```

### Passo 2: Validação Remota de Licença
```php
function meu_plugin_validar_licenca(string $chaveLicenca): array {
    if (empty($chaveLicenca)) {
        return ['ok' => false, 'error' => 'Chave de licença não configurada.', 'http_code' => 401];
    }

    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, 'https://api.meu-saas.com/v1/license/verify');
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode(['license' => $chaveLicenca]));
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_TIMEOUT, 10);
    curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
    $res = curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);

    if ($code === 200) {
        $dados = json_decode($res, true);
        return ['ok' => true, 'plano' => $dados['plan'] ?? 'pro', 'expira_em' => $dados['expires_at'] ?? null];
    }

    return ['ok' => false, 'error' => 'Licença inválida ou expirada.', 'http_code' => 403];
}
```

---

## 🛡️ 3. Regras Obrigatórias para Plugins Grátis e Premium

### ❌ Proibição Absoluta de Dados Mockados / Falsos
- **NUNCA** retorne arrays fictícios estáticos ou gráficos simulados quando credenciais estiverem ausentes.
- Sem chave/licença configurada, as actions de API devem retornar:
  ```json
  {
    "ok": false,
    "error": "API Key / Licença não configurada. Configure na aba Configurações.",
    "http_code": 401
  }
  ```
- Enrichers do Intelligence Hub devem retornar imediatamente `[]` quando sem chave:
  ```php
  if ($apiKey === '') return [];
  ```

### ⚙️ Aba "Configurações" Obrigatória no Frontend (`tab.php`)
1. **Bloco "Como Obter Acesso":** Passo a passo detalhado com links diretos para o console do provedor.
2. **Campos de Senha:** Campos de chave/token com `type="password" autocomplete="off"`.
3. **Ação de Salvar:** Salva via `{plugin}_settings_save` com feedback inline de sucesso/erro.
4. **Badge no Header:** Indicador de status de conexão redirecionando para Configurações quando desconectado.
