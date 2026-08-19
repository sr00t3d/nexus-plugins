### 🧩 Detalhes da Submissão de Plugin / Versão

- **Nome do Plugin:** <!-- Ex: Cloudflare Turnstile -->
- **Slug Oficial:** <!-- Ex: cloudflare-turnstile (deve coincidir com o nome do arquivo ZIP: slug-version.zip) -->
- **Versão:** <!-- Ex: 1.0.0 ou 1.1.0 -->
- **Categoria:** <!-- Ex: Segurança, Utilitários, OSINT, SIEM, IA -->
- **Autor / Organização:** <!-- Ex: Percio Andrade -->
- **Repositório de Código-Fonte:** <!-- Ex: https://github.com/usuario/nexus-meu-plugin -->
- **Website / Documentação Oficial:** <!-- Ex: https://exemplo.com -->

---

### 📦 Arquivo do Pacote

- [ ] Arquivo ZIP adicionado na raiz do repositório no formato `{slug}-{version}.zip` (ou `{slug}.zip`).
- [ ] O arquivo ZIP é autocontido e contém `plugin.json`, `icon.svg`, `plugin.php`, `backend.php`, `tab.php`, `lang.json` e `doc.md`.

---

### 🛡️ Checklist Obrigatório de Segurança e Qualidade

- [ ] **Sem Dados Mockados:** O plugin **NÃO** contém dados fictícios/estáticos para simulação. Caso a chave/token não esteja configurada, retorna HTTP 401.
- [ ] **Aba Configurações Obrigatória:** Contém a aba de configurações em `tab.php` com campos de senha (`type="password" autocomplete="off"`) e instruções claras.
- [ ] **Sanitização & DB:** Todas as entradas usam `nx_sn_*()` e todas as queries utilizam PDO com prepared statements.
- [ ] **Execuções Seguras:** Chamadas de shell usam exclusivamente `nx_secure_exec_*()`.
- [ ] **Nonce de CSP:** Scripts no `tab.php` possuem `nonce="<?= $csp_nonce ?>"`.
- [ ] **Testado no NEXUS:** O plugin foi instalado e testado em ambiente local NEXUS.

---

### 📝 Notas da Versão / Changelog

<!-- Descreva as principais novidades, correções ou melhorias desta versão -->
- Release inicial / Novas funcionalidades:
