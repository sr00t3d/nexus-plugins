# 15. Sanitizadores Nativos & Helpers de Segurança (`nx_sn_*` e `nx_secure_exec_*`)

O NEXUS implementa uma política de segurança zero-trust. Todas as entradas de usuários, parâmetros externos, caminhos de arquivos e chamadas de sistema devem passar obrigatoriamente pelos helpers de segurança definidos em `nx-config.php`.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](15-Native-Sanitizers-And-Security-Helpers.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](15-Sanitizadores-Nativos-y-Seguridad.es.md)

---

## 🛡️ 1. Família de Sanitização (`nx_sn_*`)

| Função | Assinatura | Finalidade & Proteção |
|---|---|---|
| `nx_sn_string` | `nx_sn_string($str, $maxLen = 255)` | Remove tags, espaços extras, impede injeção de byte nulo e limita tamanho. |
| `nx_sn_int` | `nx_sn_int($val, $min = null, $max = null)` | Converte para inteiro e valida intervalo numérico (mín/máx). |
| `nx_sn_email` | `nx_sn_email($email)` | Valida sintaxe de e-mail, remove espaços e converte para minúsculas. |
| `nx_sn_url` | `nx_sn_url($url)` | Valida URLs permitindo estritamente protocolos `http://` e `https://`. |
| `nx_sn_domain` | `nx_sn_domain($domain)` | Valida sintaxe de FQDN, removendo protocolos e caminhos (`sub.site.com`). |
| `nx_sn_ip` | `nx_sn_ip($ip)` | Valida endereços IPv4 e IPv6 legítimos. |
| `nx_sn_hash` | `nx_sn_hash($hash)` | Valida hashes criptográficos (MD5, SHA-1, SHA-256). |
| `nx_sn_path` | `nx_sn_path($path, $allowedDir = '')` | **Anti Path-Traversal.** Garante que caminhos fiquem restritos ao diretório permitido. |
| `nx_sn_html` | `nx_sn_html($html, $allowTags = [])` | **Anti-XSS.** Parsing via DOMDocument; remove `<script>`, handlers `onclick`, `javascript:`. |
| `nx_sn_js` | `nx_sn_js($value)` | Escapa valores para injeção segura em JavaScript (`\uXXXX`). |
| `nx_sn_json` | `nx_sn_json($json)` | Valida e decodifica JSON de forma segura. |
| `nx_sn_php` | `nx_sn_php($code)` | Valida sintaxe PHP sem executar o código (`php -l` via proc_open). |

---

## ⚡ 2. Execução Segura de Comandos (`nx_secure_exec_*`)

> **REGRA CRÍTICA:** Nunca utilize `exec()`, `shell_exec()`, `system()` ou `passthru()` diretamente. Todas as execuções de sistema devem passar pelos helpers nativos com array de argumentos (sem shell intermediário).

### `nx_secure_exec(array $cmd, ?string $cwd = null, ?array $env = null): string`
Executa o comando e retorna a saída combinada (stdout + stderr) como string:
```php
$texto = nx_secure_exec(['pdftotext', '/tmp/documento.pdf', '-']);
```

### `nx_secure_exec_status(array $cmd, ?string $cwd, ?array $env, array &$output): int`
Executa o comando e retorna o **código de saída** (`0` = sucesso), preenchendo o array `$output`:
```php
$linhas = [];
$status = nx_secure_exec_status(
    ['nmap', '-sV', '-p', '80,443', $targetIp],
    null,
    null,
    $linhas
);
```

### `nx_secure_exec_bg(array $cmd, ?string $stdin_data = null): void`
Inicia um processo em background sem bloquear a resposta HTTP do usuário:
```php
$payload = json_encode(['task_id' => $taskId]);
nx_secure_exec_bg(['php', __DIR__ . '/worker.php'], $payload);
```
