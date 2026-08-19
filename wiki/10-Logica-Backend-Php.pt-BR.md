# 10. Lógica de Backend (`backend.php`)

O arquivo `backend.php` concentra a lógica de negócio do plugin: acesso a banco de dados, chamadas a APIs externas, camadas de cache e histórico de execuções.

---

### 🌐 Idiomas
- 🇬🇧 [**English (en)**](10-Backend-Php-Logic.md)
- 🇧🇷 **Português (pt-BR - Atual)**
- 🇪🇸 [**Español (es)**](10-Logica-Backend-Php.es.md)

---

## 🏛️ 1. Padrões Obrigatórios

1. **Persistência via `DB`:** Queries com prepared statements e sanitização `nx_sn_*()`.
2. **Camada de Cache:** Armazene respostas de APIs externas para evitar lentidão e esgotamento de cotas.
3. **Tratamento de Erros:** Quando sem chave de API, retorne HTTP 401 com mensagem amigável para guiar o usuário até as Configurações.
