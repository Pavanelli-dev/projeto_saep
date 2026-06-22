-- ============================================================
-- SAEP_DB - Sistema de Gestão de Estoque
-- Banco de dados: saep_db (arquivo saep_db.sqlite)
-- ============================================================

-- Tabela de usuários
CREATE TABLE IF NOT EXISTS usuarios (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    nome     TEXT    NOT NULL,
    username TEXT    NOT NULL UNIQUE,
    senha    TEXT    NOT NULL  -- SHA-256
);

-- Tabela de produtos
CREATE TABLE IF NOT EXISTS produtos (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    nome            TEXT    NOT NULL,
    categoria       TEXT    NOT NULL,
    unidade_medida  TEXT    NOT NULL,
    quantidade      REAL    NOT NULL DEFAULT 0,
    estoque_minimo  REAL    NOT NULL DEFAULT 0,
    validade        TEXT,               -- YYYY-MM-DD
    descricao       TEXT
);

-- Tabela de movimentações
CREATE TABLE IF NOT EXISTS movimentacoes (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    produto_id          INTEGER NOT NULL,
    tipo                TEXT    NOT NULL CHECK(tipo IN ('entrada','saida')),
    quantidade          REAL    NOT NULL,
    data_movimentacao   TEXT    NOT NULL,  -- YYYY-MM-DD
    usuario_id          INTEGER NOT NULL,
    observacao          TEXT,
    FOREIGN KEY (produto_id) REFERENCES produtos(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

-- ============================================================
-- POPULAÇÃO INICIAL (mínimo 3 registros por tabela)
-- Senhas em SHA-256: "admin123" e "123456"
-- ============================================================

INSERT INTO usuarios (nome, username, senha) VALUES
    ('Administrador', 'admin',   '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9'),
    ('Maria Silva',   'maria',   '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92'),
    ('João Souza',    'joao',    '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92');
-- admin123 → ef92b778...  |  123456 → 8d969eef...

INSERT INTO produtos (nome, categoria, unidade_medida, quantidade, estoque_minimo, validade, descricao) VALUES
    ('Cimento CP-II 50kg',    'Cimento',    'Saco',  80,  20, '2025-12-31', 'Cimento Portland composto para uso geral'),
    ('Areia Média',           'Agregado',   'm³',    15,   5, NULL,         'Areia média para argamassa e concreto'),
    ('Brita 1',               'Agregado',   'm³',    10,   4, NULL,         'Brita graduada nº 1 para concreto'),
    ('Tinta Látex Branca 18L','Tinta',      'Lata',  25,  10, '2026-06-30', 'Tinta látex PVA branca para interiores'),
    ('Argamassa AC-II 20kg',  'Argamassa',  'Saco',  60,  15, '2025-09-30', 'Argamassa colante para revestimento cerâmico'),
    ('Tijolo Cerâmico 9 furos','Alvenaria', 'Milheiro', 8,  3, NULL,        'Tijolo cerâmico padrão para alvenaria'),
    ('Vergalhão CA-50 Ø12mm', 'Ferragem',  'Barra',  200, 50, NULL,        'Vergalhão de aço CA-50 12mm x 12m');

INSERT INTO movimentacoes (produto_id, tipo, quantidade, data_movimentacao, usuario_id, observacao) VALUES
    (1, 'entrada', 100, '2024-08-01', 1, 'Compra inicial de estoque'),
    (1, 'saida',    20, '2024-08-10', 2, 'Venda para obra Rua das Flores'),
    (2, 'entrada',  20, '2024-08-02', 1, 'Reposição de areia média'),
    (2, 'saida',     5, '2024-08-12', 2, 'Saída para cliente João Ferreira'),
    (3, 'entrada',  15, '2024-08-03', 1, 'Entrada inicial de brita'),
    (3, 'saida',     5, '2024-08-15', 3, 'Uso em obra interna'),
    (4, 'entrada',  30, '2024-08-05', 1, 'Compra de tinta branca'),
    (5, 'entrada',  80, '2024-08-06', 1, 'Estoque inicial argamassa'),
    (5, 'saida',    20, '2024-08-20', 2, 'Pedido cliente 0042');
