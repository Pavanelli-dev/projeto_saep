# SAEP — Sistema de Almoxarifado de Materiais de Construção

## Como executar

### Requisitos
- Python 3.10 ou superior
- Flask (`pip install flask`)

### Passo a passo

```bash
# 1. Acesse a pasta do sistema
cd sistema

# 2. Instale o Flask (caso não tenha)
pip install flask

# 3. Inicie o servidor
python app.py

# 4. Abra no navegador
http://localhost:5000/pages/login.html
```

### Credenciais padrão

| Usuário | Senha     |
|---------|-----------|
| admin   | admin123  |
| maria   | 123456    |
| joao    | 123456    |

---

## Estrutura do projeto

```
saep/
├── docs/
│   └── documentacao.md        # Entregas 1, 8 e 9
├── saep_db.sql                 # Script SQL (Entrega 3)
├── README.md
└── sistema/                   # Código-fonte (Entregas 4-7)
    ├── app.py                 # Backend Flask (servidor + API REST)
    ├── saep_db.sqlite         # Banco de dados SQLite (gerado automaticamente)
    └── public/
        ├── css/
        │   └── style.css
        ├── js/
        │   └── utils.js
        └── pages/
            ├── login.html     # Entrega 4 — Autenticação
            ├── dashboard.html # Entrega 5 — Interface Principal
            ├── produtos.html  # Entrega 6 — Cadastro de Produtos
            └── estoque.html   # Entrega 7 — Gestão de Estoque
```

## Funcionalidades implementadas

- ✅ Login com validação e mensagem de erro
- ✅ Logout com redirecionamento
- ✅ Dashboard com resumo e alertas
- ✅ Cadastro de produtos (CRUD completo)
- ✅ Busca de produtos por nome/categoria
- ✅ Validação de formulários com alertas
- ✅ Listagem ordenada alfabeticamente (Bubble Sort)
- ✅ Movimentações de entrada e saída
- ✅ Alerta automático de estoque mínimo
- ✅ Histórico completo com responsável e data
