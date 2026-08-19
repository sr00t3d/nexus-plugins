# 15. Native Sanitizers & Security Helpers (`nx_sn_*` & `nx_secure_exec_*`)

NEXUS enforces a zero-trust input policy. All external parameters, user inputs, file paths, and shell arguments must pass through native security helpers declared globally in `nx-config.php`.

---

### 🌐 Translations
- 🇬🇧 **English (Current)**
- 🇧🇷 [**Português (pt-BR)**](15-Sanitizadores-Nativos-e-Seguranca.pt-BR.md)
- 🇪🇸 [**Español (es)**](15-Sanitizadores-Nativos-y-Seguridad.es.md)

---

## 🛡️ 1. Input Sanitization Helpers (`nx_sn_*`)

| Helper | Signature | Purpose & Protection |
|---|---|---|
| `nx_sn_string` | `nx_sn_string($str, $maxLen = 255)` | Strips tags, trims whitespace, prevents NULL byte injection, truncates to length. |
| `nx_sn_int` | `nx_sn_int($val, $min = null, $max = null)` | Casts to integer, validates bounds within minimum and maximum values. |
| `nx_sn_email` | `nx_sn_email($email)` | Validates email syntax, trims, lowercases, and normalizes string. |
| `nx_sn_url` | `nx_sn_url($url)` | Validates URL format; enforces `http://` or `https://` protocol only. |
| `nx_sn_domain` | `nx_sn_domain($domain)` | Validates FQDN domain name syntax, removes protocols and path components. |
| `nx_sn_ip` | `nx_sn_ip($ip)` | Validates IPv4 or IPv6 address format. |
| `nx_sn_hash` | `nx_sn_hash($hash)` | Validates cryptographic hashes (MD5, SHA-1, SHA-256). |
| `nx_sn_path` | `nx_sn_path($path, $allowedDir = '')` | **Anti-Directory Traversal.** Resolves path and verifies it stays inside allowed bounds. |
| `nx_sn_html` | `nx_sn_html($html, $allowTags = [])` | **Anti-XSS.** Robust DOMDocument parsing; removes `<script>`, event handlers, `javascript:`. |
| `nx_sn_js` | `nx_sn_js($value)` | Escapes values for safe inline embedding in `<script>` tags (`\uXXXX` encoding). |
| `nx_sn_json` | `nx_sn_json($json)` | Validates and decodes JSON safely; returns associative array or null. |
| `nx_sn_php` | `nx_sn_php($code)` | Lints PHP syntax without executing (`php -l` via proc_open). |

### Practical Code Example
```php
// backend.php or API Action

$targetDomain = nx_sn_domain($_GET['domain'] ?? '');
$maxResults   = nx_sn_int($_GET['limit'] ?? 10, 1, 100);
$userEmail    = nx_sn_email($_POST['email'] ?? '');
$safeHtml     = nx_sn_html($_POST['notes'] ?? '');
$targetPath   = nx_sn_path($_POST['filepath'] ?? '', '/var/www/uploads');

if (!$targetDomain) {
    api_err('Domínio inválido fornecido.', 400);
}
```

---

## ⚡ 2. Safe Process Execution (`nx_secure_exec_*`)

> **CRITICAL SECURITY RULE:** Never use `exec()`, `shell_exec()`, `system()`, or `passthru()` directly. All external processes must run via `nx_secure_exec_*` using argument arrays (`proc_open` without an intermediary shell).

### `nx_secure_exec(array $cmd, ?string $cwd = null, ?array $env = null): string`
Executes a process with an argument array and returns stdout + stderr as string:
```php
$output = nx_secure_exec(['pdftotext', '/tmp/document.pdf', '-']);
```

### `nx_secure_exec_status(array $cmd, ?string $cwd, ?array $env, array &$output): int`
Executes a process and returns the **exit code** (`0` = success), filling `$output` array with lines:
```php
$lines = [];
$code = nx_secure_exec_status(
    ['nmap', '-sV', '-p', '80,443', $targetIp],
    null,
    null,
    $lines
);

if ($code !== 0) {
    error_log('Scan failed with code: ' . $code);
}
```

### `nx_secure_exec_bg(array $cmd, ?string $stdin_data = null): void`
Spawns a background process without blocking the HTTP request:
```php
$payload = json_encode(['task_id' => $taskId, 'action' => 'deep_scan']);
nx_secure_exec_bg(['php', __DIR__ . '/async_worker.php'], $payload);
```

### `nx_split_shell_args(string $cmd): array`
Safely tokenizes a command string respecting single and double quotes into an array of arguments:
```php
$args = nx_split_shell_args("scan --target 'my domain.com' --output json");
// → ['scan', '--target', 'my domain.com', '--output', 'json']
```
