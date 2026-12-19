# 📦 Inventory API

API REST para pequenas empresas gerenciarem seus estoques, com controle de produtos, movimentações, alertas de estoque mínimo e permissões de usuário.

> 🚧 Projeto em desenvolvimento.

## Funcionalidades

- [ ] Cadastro e gerenciamento de produtos
- [ ] Cadastro de categorias e fornecedores
- [ ] Entrada e saída de mercadorias
- [ ] Controle de quantidade disponível
- [ ] Histórico de movimentações
- [ ] Alertas de estoque mínimo
- [ ] Autenticação de usuários (JWT)
- [ ] Permissões de administrador e funcionário
- [ ] Filtros, paginação e pesquisa

## Tecnologias

| Tecnologia | Utilização |
|------------|------------|
| Python | Linguagem |
| FastAPI | Construção da API |
| SQLAlchemy | ORM |
| Pydantic | Validação de dados |
| PostgreSQL | Banco de dados |
| Alembic | Migrações |
| Pytest | Testes |
| Docker | Ambiente de execução |

## Arquitetura

Arquitetura em camadas, com responsabilidades separadas:

​```
Cliente HTTP (Postman / Insomnia)
        ↓
Routes e Schemas (FastAPI)
        ↓
Services (regras de negócio)
        ↓
Repositories (persistência)
        ↓
PostgreSQL
​```
