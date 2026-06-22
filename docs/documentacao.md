# SAEP — Documentação do Sistema
## Sistema de Almoxarifado para Materiais de Construção

---

## ENTREGA 01 — Requisitos Funcionais

| RF   | Descrição |
|------|-----------|
| RF01 | O sistema deve permitir o cadastro de usuários com nome, nome de usuário e senha. |
| RF02 | O sistema deve autenticar o usuário por meio de login com usuário e senha, exibindo mensagem de erro em caso de falha. |
| RF03 | O sistema deve permitir que o usuário realize logout, redirecionando à tela de login. |
| RF04 | O sistema deve exibir o nome do usuário autenticado na interface principal. |
| RF05 | O sistema deve permitir o cadastro de produtos com: nome, categoria, unidade de medida, quantidade, estoque mínimo, data de validade e descrição. |
| RF06 | O sistema deve listar todos os produtos cadastrados em formato de tabela, carregados automaticamente ao abrir a interface. |
| RF07 | O sistema deve permitir busca de produtos por nome ou categoria. |
| RF08 | O sistema deve permitir a edição de produtos já cadastrados. |
| RF09 | O sistema deve permitir a exclusão de produtos cadastrados, com confirmação prévia. |
| RF10 | O sistema deve validar os campos do formulário de produto, exibindo alertas em caso de ausência ou inserção inválida de dados. |
| RF11 | O sistema deve listar os produtos em ordem alfabética na interface de gestão de estoque, utilizando algoritmo de ordenação (Bubble Sort). |
| RF12 | O sistema deve permitir o registro de movimentações de estoque, identificando o tipo (entrada ou saída), quantidade e data. |
| RF13 | O sistema deve registrar o usuário responsável e a data de cada movimentação no histórico. |
| RF14 | O sistema deve verificar automaticamente o nível de estoque a cada saída registrada, emitindo alerta se o estoque ficar abaixo do mínimo configurado. |
| RF15 | O sistema deve exibir o histórico completo de movimentações com produto, tipo, quantidade, data e responsável. |

---

## ENTREGA 02 — Diagrama Entidade-Relacionamento (DER)

```
┌─────────────────────┐          ┌──────────────────────────┐
│      USUARIOS       │          │       MOVIMENTACOES       │
├─────────────────────┤          ├──────────────────────────┤
│ PK id (INT)         │◄────────│ FK usuario_id (INT)       │
│    nome (TEXT)      │    N    │ PK id (INT)               │
│    username (TEXT)  │         │ FK produto_id (INT)       │
│    senha (TEXT)     │         │    tipo (TEXT)            │
└─────────────────────┘         │    quantidade (REAL)      │
                                │    data_movimentacao(TEXT)│
                                │    observacao (TEXT)      │
┌─────────────────────┐         └──────────────────────────┘
│      PRODUTOS       │◄──── N ──────────────────┘
├─────────────────────┤
│ PK id (INT)         │
│    nome (TEXT)      │
│    categoria (TEXT) │
│    unidade_medida   │
│    quantidade(REAL) │
│    estoque_minimo   │
│    validade (TEXT)  │
│    descricao (TEXT) │
└─────────────────────┘

Relacionamentos:
- Um USUARIO registra N MOVIMENTACOES
- Um PRODUTO possui N MOVIMENTACOES
```

---

## ENTREGA 08 — Descritivo de Casos de Teste

### 8.1 Casos de Teste

| CT   | Requisito | Descrição | Pré-condição | Procedimento | Resultado Esperado |
|------|-----------|-----------|--------------|--------------|-------------------|
| CT01 | RF02 | Login com dados válidos | Usuário cadastrado no BD | Informar usuario: `admin`, senha: `admin123` e clicar em Entrar | Redirecionamento ao dashboard com nome do usuário exibido |
| CT02 | RF02 | Login com senha incorreta | Usuário cadastrado | Informar senha errada e clicar em Entrar | Exibir mensagem "Usuário ou senha incorretos" |
| CT03 | RF02 | Login com campos vazios | Nenhum | Clicar em Entrar sem preencher | Exibir mensagem "Preencha usuário e senha" |
| CT04 | RF03 | Logout | Usuário logado | Clicar em "Sair" na barra superior | Redirecionamento à tela de login; sessão encerrada |
| CT05 | RF05 | Cadastro de produto válido | Usuário logado | Preencher todos os campos obrigatórios e salvar | Produto aparece na listagem; toast de sucesso exibido |
| CT06 | RF10 | Cadastro com campos obrigatórios vazios | Usuário logado | Tentar salvar produto sem preencher nome | Mensagem de erro no campo; produto não é salvo |
| CT07 | RF07 | Busca por produto | Produtos cadastrados | Digitar "Cimento" no campo de busca e confirmar | Tabela exibe apenas produtos com "Cimento" no nome ou categoria |
| CT08 | RF08 | Edição de produto | Produto cadastrado | Clicar em Editar, alterar nome, salvar | Produto atualizado na listagem |
| CT09 | RF09 | Exclusão de produto | Produto cadastrado | Clicar no ícone 🗑, confirmar exclusão | Produto removido da listagem |
| CT10 | RF12 | Registrar entrada de estoque | Produto cadastrado | Selecionar produto, tipo Entrada, qtd 10, data e salvar | Quantidade do produto aumenta; movimentação aparece no histórico |
| CT11 | RF12 | Registrar saída de estoque | Produto com estoque > 0 | Selecionar produto, tipo Saída, qtd 5, data e salvar | Quantidade do produto diminui; movimentação aparece no histórico |
| CT12 | RF14 | Alerta de estoque crítico | Produto com qtd próxima do mínimo | Registrar saída que leve estoque abaixo do mínimo | Modal de alerta é exibido informando o produto e quantidades |
| CT13 | RF11 | Ordenação por Bubble Sort | Produtos cadastrados | Acessar tela de Gestão de Estoque | Produtos listados em ordem alfabética |
| CT14 | RF13 | Rastreabilidade de movimentações | Movimentação registrada | Verificar coluna "Responsável" no histórico | Nome do usuário logado é registrado corretamente |

### 8.2 Ferramentas e Ambientes de Teste

**Ambiente de Teste:**
- Sistema Operacional: Ubuntu 22.04 LTS (ou Windows 10/11)
- Navegador: Google Chrome (versão 120+) ou Mozilla Firefox (versão 120+)
- Servidor local: Python 3.x com Flask rodando na porta 5000
- Banco de dados: SQLite 3 (arquivo saep_db.sqlite)

**Ferramentas Utilizadas:**
- **Teste manual de interface:** Navegador web com DevTools (F12)
- **Teste de API:** curl ou Postman (para endpoints REST)
- **Teste de banco:** DB Browser for SQLite
- **Visualização de erros:** Console do navegador (DevTools > Console)

---

## ENTREGA 09 — Lista de Requisitos de Infraestrutura

| Item | Descrição |
|------|-----------|
| **SGBD** | SQLite 3 (versão 3.39+) — embutido no Python via módulo `sqlite3` |
| **Linguagem de Programação** | Python 3.10+ (backend Flask) + JavaScript ES6 (frontend vanilla) |
| **Framework Backend** | Flask 3.x |
| **Sistema Operacional** | Ubuntu 22.04 LTS / Windows 10 ou superior |
| **Navegador** | Google Chrome 120+ ou Mozilla Firefox 120+ |
| **Dependências Python** | flask |
| **Porta padrão** | 5000 (HTTP local) |
