# 01. Como Enviar um Plugin para o NEXUS

Este guia orienta você em todo o fluxo de desenvolvimento, empacotamento e publicação de um novo plugin no **Repositório Central do NEXUS**.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](01-Submitting-a-Plugin.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](01-Enviar-Plugin.es.md)

---

## 🛠️ Passo 1: Desenvolver em um Repositório Independente

Mantenha o código-fonte em um repositório Git separado (ex: `https://github.com/seu-usuario/nexus-meu-plugin`).

Dentro do ambiente local do NEXUS, desenvolva o plugin em:
```
plugins/{plugin-slug}/
├── plugin.json         # Manifesto e metadados
├── plugin.php          # Hooks e entry point
├── backend.php         # Lógica de backend
├── tab.php             # View Alpine.js
├── lang.json           # Dicionário pt_BR e en_US
├── doc.md              # Documentação interna
├── fastr.json          # Comandos slash do terminal
├── icon.svg            # Ícone vetorial SVG
└── install.sql         # Schema inicial do banco (se necessário)
```

---

## 📦 Passo 2: Gerar o Pacote ZIP Compilado

Empacote o plugin em um arquivo limpo e autocontido seguindo o padrão `{slug}-{versao}.zip`:

```bash
# Acesse o diretório do seu plugin
cd plugins/meu-plugin

# Remova arquivos ocultos e temporários do sistema
find . -name ".DS_Store" -delete
find . -name "__MACOSX" -delete

# Crie o pacote ZIP versionado
cd ..
zip -r meu-plugin-1.0.0.zip meu-plugin/ -x "*.git*" "*.github*" "*node_modules*" "*.DS_Store*" "*tests*"
```

---

## 🚀 Passo 3: Formas de Envio

Você pode submeter seu plugin de duas formas:

### Opção A: Formulário Interativo de Issue no GitHub (Recomendado)
1. Acesse [**Issues → New Issue → 🧩 Submeter Novo Plugin**](https://github.com/sr00t3d/nexus-plugins/issues/new?template=submit_plugin.yml).
2. Preencha os campos do formulário:
   * **Nome e Slug do Plugin** (ex: `Cloudflare Turnstile` / `cloudflare-turnstile`)
   * **Versão Inicial** (ex: `1.0.0`)
   * **Categoria** (ex: `Segurança`, `OSINT`, `SIEM`, `Utilitários`)
   * **Link do Repositório de Código-Fonte**
   * **Checklist de Conformidade de Segurança**
3. Envie a issue. Nossa equipe revisará o código e preparará o PR de integração.

### Opção B: Pull Request Direto
1. Faça um Fork de [**github.com/sr00t3d/nexus-plugins**](https://github.com/sr00t3d/nexus-plugins).
2. Adicione o arquivo `meu-plugin-1.0.0.zip` na raiz do repositório.
3. Faça o commit:
   ```bash
   git commit -m "feat(plugin): add meu-plugin-1.0.0.zip"
   ```
4. Abra um Pull Request contra o branch `main`.
5. Preencha o checklist pré-configurado no template do PR.

---

## 🔍 Ciclo de Revisão e Aprovação

1. **Validação Automatizada no CI:** O script `scripts/build_catalog.py` analisa o `plugin.json` interno, confere a presença dos arquivos obrigatórios e valida a segurança de queries SQL.
2. **Revisão Manual de Segurança:** Os mantenedores conferem:
   * Ausência de dados mockados/falsos.
   * Credenciais salvas com campos `type="password"`.
   * Queries usando PDO com prepared statements.
   * Comandos de sistema usando `nx_secure_exec_*()`.
3. **Merge e Publicação:** Após o merge, o GitHub Action atualiza o `catalog.json` automaticamente e o plugin fica instantaneamente disponível para instalação na Central do NEXUS!
