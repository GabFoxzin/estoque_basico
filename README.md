# Sistema de Estoque Básico

Sistema web de controle de estoque desenvolvido em **Python** com **Django**, criado como projeto prático em parceria com o **SENAI**.

---

## Funcionalidades

A partir da estrutura da aplicação `produtos`, o sistema contempla:

- **Listagem de Produtos (`/`):** Visualização dos itens cadastrados em estoque.
- **Cadastro de Produtos (`/cadastrar/`):** Adição de novos itens ao banco de dados utilizando formulário Django (`ModelForm`).
- **Edição de Produtos (`/editar/<int:id>/`):** Atualização das informações de itens existentes.
- **Exclusão de Produtos (`/excluir/<int:id>/`):** Remoção de registros do estoque.
- **Painel Administrativo (`/admin/`):** Interface nativa do Django para gerenciamento dos dados.

---

## Tecnologias Utilizadas

- **Linguagem:** Python 3
- **Framework:** Django
- **Banco de Dados:** SQLite3 (`db.sqlite3`)
- **Front-end:** HTML5, CSS3 e Django Templates

---

## Estrutura do Repositório

```text
estoque_basico/
├── config/                  # Configurações principais do projeto Django
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── produtos/                # Aplicação principal de controle de estoque
│   ├── migrations/          # Histórico de migrações do banco de dados
│   ├── templates/           # Templates HTML (home, cadastrar, editar)
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── db.sqlite3               # Banco de dados SQLite local
└── manage.py                # Utilitário de linha de comando do Django
