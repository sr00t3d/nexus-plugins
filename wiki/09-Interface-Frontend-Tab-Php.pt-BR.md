# 09. Interface Frontend (`tab.php`)

O arquivo `tab.php` define a visualização renderizada no NEXUS quando o usuário acessa a aba do plugin. Construído em **Alpine.js v3** e **Tailwind CSS**, ele deve ser responsivo, rápido e conter obrigatoriamente a aba de **Configurações**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](09-Frontend-Tab-Php.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](09-Interfaz-Frontend-Tab-Php.es.md)

---

## 🏗️ 1. Padrão Obrigatório da Aba "Configurações"

Toda extensão que requer chaves de API deve seguir o padrão:
1. **Instruções Detalhadas:** Bloco de onboarding `bg-{cor}-50/50` com links e requisitos de plano.
2. **Inputs com Máscara:** Campos `type="password" autocomplete="off"`.
3. **Feedback Inline:** Mensagens de sucesso ou erro diretamente na interface (sem `alert()` nativo).
4. **Nonce CSP:** Todas as tags `<script>` com `nonce="<?= $csp_nonce ?>"`.
