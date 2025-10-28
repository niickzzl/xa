from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3

app = Flask(__name__, static_folder='static')
CORS(app)

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            descricao TEXT,
            imagem TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

def get_all_products():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    produtos = conn.execute('SELECT * FROM produtos').fetchall()
    conn.close()
    return [dict(p) for p in produtos]

@app.route('/produtos', methods=['GET'])
def listar_produtos():
    return jsonify(get_all_products())

@app.route('/produtos', methods=['POST'])
def adicionar_produto():
    data = request.get_json()
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO produtos (nome, preco, descricao, imagem)
        VALUES (?, ?, ?, ?)
    ''', (data['nome'], data['preco'], data['descricao'], data['imagem']))
    conn.commit()
    conn.close()
    return jsonify({'mensagem': 'Produto adicionado com sucesso!'}), 201

@app.route('/produtos/<int:id>', methods=['PUT'])
def atualizar_produto(id):
    data = request.get_json()
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE produtos SET nome=?, preco=?, descricao=?, imagem=? WHERE id=?
    ''', (data['nome'], data['preco'], data['descricao'], data['imagem'], id))
    conn.commit()
    conn.close()
    return jsonify({'mensagem': 'Produto atualizado com sucesso!'})

@app.route('/produtos/<int:id>', methods=['DELETE'])
def deletar_produto(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM produtos WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'mensagem': 'Produto deletado com sucesso!'})

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

if __name__ == '__main__':
    app.run(debug=True)
