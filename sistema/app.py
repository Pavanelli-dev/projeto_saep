from flask import Flask, request, jsonify, session, send_from_directory
import sqlite3
import hashlib
import os
from datetime import datetime

app = Flask(__name__, static_folder='public', static_url_path='')
app.secret_key = 'saep_secret_key_2024'

DB_PATH = os.path.join(os.path.dirname(__file__), 'saep_db.sqlite')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Não autenticado'}), 401
        return f(*args, **kwargs)
    return decorated

# ── Serve pages ──────────────────────────────────────────────
@app.route('/')
def index():
    return send_from_directory('public', 'pages/login.html')

@app.route('/pages/<path:filename>')
def pages(filename):
    return send_from_directory('public/pages', filename)

# ── Auth ─────────────────────────────────────────────────────
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '')
    if not username or not password:
        return jsonify({'error': 'Usuário e senha são obrigatórios'}), 400
    db = get_db()
    user = db.execute('SELECT * FROM usuarios WHERE username=? AND senha=?',
                      (username, hash_password(password))).fetchone()
    db.close()
    if not user:
        return jsonify({'error': 'Usuário ou senha incorretos'}), 401
    session['user_id'] = user['id']
    session['username'] = user['nome']
    return jsonify({'message': 'Login realizado', 'nome': user['nome']})

@app.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'message': 'Logout realizado'})

@app.route('/api/me')
@login_required
def me():
    return jsonify({'nome': session.get('username')})

# ── Produtos ─────────────────────────────────────────────────
@app.route('/api/produtos', methods=['GET'])
@login_required
def listar_produtos():
    busca = request.args.get('busca', '')
    db = get_db()
    if busca:
        rows = db.execute(
            "SELECT * FROM produtos WHERE nome LIKE ? OR categoria LIKE ? ORDER BY nome",
            (f'%{busca}%', f'%{busca}%')).fetchall()
    else:
        rows = db.execute("SELECT * FROM produtos ORDER BY nome").fetchall()
    db.close()
    return jsonify([dict(r) for r in rows])

@app.route('/api/produtos', methods=['POST'])
@login_required
def criar_produto():
    d = request.get_json()
    campos = ['nome', 'categoria', 'unidade_medida', 'quantidade', 'estoque_minimo', 'validade']
    for c in ['nome', 'categoria', 'unidade_medida']:
        if not d.get(c):
            return jsonify({'error': f'Campo "{c}" é obrigatório'}), 400
    try:
        qtd = float(d.get('quantidade', 0))
        emin = float(d.get('estoque_minimo', 0))
    except ValueError:
        return jsonify({'error': 'Quantidade e estoque mínimo devem ser números'}), 400
    db = get_db()
    db.execute(
        "INSERT INTO produtos (nome, categoria, unidade_medida, quantidade, estoque_minimo, validade, descricao) VALUES (?,?,?,?,?,?,?)",
        (d['nome'], d['categoria'], d['unidade_medida'], qtd, emin, d.get('validade'), d.get('descricao')))
    db.commit()
    db.close()
    return jsonify({'message': 'Produto criado com sucesso'}), 201

@app.route('/api/produtos/<int:pid>', methods=['PUT'])
@login_required
def editar_produto(pid):
    d = request.get_json()
    for c in ['nome', 'categoria', 'unidade_medida']:
        if not d.get(c):
            return jsonify({'error': f'Campo "{c}" é obrigatório'}), 400
    try:
        qtd = float(d.get('quantidade', 0))
        emin = float(d.get('estoque_minimo', 0))
    except ValueError:
        return jsonify({'error': 'Quantidade e estoque mínimo devem ser números'}), 400
    db = get_db()
    db.execute(
        "UPDATE produtos SET nome=?, categoria=?, unidade_medida=?, quantidade=?, estoque_minimo=?, validade=?, descricao=? WHERE id=?",
        (d['nome'], d['categoria'], d['unidade_medida'], qtd, emin, d.get('validade'), d.get('descricao'), pid))
    db.commit()
    db.close()
    return jsonify({'message': 'Produto atualizado'})

@app.route('/api/produtos/<int:pid>', methods=['DELETE'])
@login_required
def deletar_produto(pid):
    db = get_db()
    db.execute("DELETE FROM produtos WHERE id=?", (pid,))
    db.commit()
    db.close()
    return jsonify({'message': 'Produto removido'})

# ── Movimentações ─────────────────────────────────────────────
@app.route('/api/movimentacoes', methods=['GET'])
@login_required
def listar_movimentacoes():
    db = get_db()
    rows = db.execute("""
        SELECT m.*, p.nome as produto_nome, u.nome as usuario_nome
        FROM movimentacoes m
        JOIN produtos p ON p.id = m.produto_id
        JOIN usuarios u ON u.id = m.usuario_id
        ORDER BY m.data_movimentacao DESC
    """).fetchall()
    db.close()
    return jsonify([dict(r) for r in rows])

@app.route('/api/movimentacoes', methods=['POST'])
@login_required
def registrar_movimentacao():
    d = request.get_json()
    produto_id = d.get('produto_id')
    tipo = d.get('tipo')  # 'entrada' ou 'saida'
    quantidade = d.get('quantidade')
    data_mov = d.get('data_movimentacao')

    if not all([produto_id, tipo, quantidade, data_mov]):
        return jsonify({'error': 'Todos os campos são obrigatórios'}), 400
    if tipo not in ('entrada', 'saida'):
        return jsonify({'error': 'Tipo inválido'}), 400
    try:
        quantidade = float(quantidade)
        if quantidade <= 0:
            raise ValueError
    except ValueError:
        return jsonify({'error': 'Quantidade deve ser um número positivo'}), 400

    db = get_db()
    produto = db.execute("SELECT * FROM produtos WHERE id=?", (produto_id,)).fetchone()
    if not produto:
        db.close()
        return jsonify({'error': 'Produto não encontrado'}), 404

    nova_qtd = produto['quantidade'] + quantidade if tipo == 'entrada' else produto['quantidade'] - quantidade
    if nova_qtd < 0:
        db.close()
        return jsonify({'error': 'Estoque insuficiente para saída'}), 400

    db.execute("UPDATE produtos SET quantidade=? WHERE id=?", (nova_qtd, produto_id))
    db.execute(
        "INSERT INTO movimentacoes (produto_id, tipo, quantidade, data_movimentacao, usuario_id, observacao) VALUES (?,?,?,?,?,?)",
        (produto_id, tipo, quantidade, data_mov, session['user_id'], d.get('observacao')))
    db.commit()

    alerta = None
    if nova_qtd < produto['estoque_minimo']:
        alerta = f"⚠️ Estoque de '{produto['nome']}' abaixo do mínimo! ({nova_qtd} {produto['unidade_medida']} / mínimo: {produto['estoque_minimo']})"

    db.close()
    return jsonify({'message': 'Movimentação registrada', 'alerta': alerta, 'nova_quantidade': nova_qtd})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
