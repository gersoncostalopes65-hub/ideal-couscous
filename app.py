from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from models import db, Produto, ContaFinanceira

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:senha@localhost/apt_db'  # Ajuste user/senha/DB (instale PostgreSQL local se não tiver)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.route('/api/produtos', methods=['POST'])
def add_produto():
    data = request.json
    novo = Produto(nome=data['nome'], quantidade=data['quantidade'], preco_custo=data['preco_custo'], preco_venda=data['preco_venda'], aliquota_icms=data.get('aliquota_icms', 0.18))
    db.session.add(novo)
    db.session.commit()
    return jsonify({"msg": "Produto adicionado"}), 201

@app.route('/api/produtos', methods=['GET'])
def get_produtos():
    produtos = Produto.query.all()
    return jsonify([{"id": p.id, "nome": p.nome, "quantidade": p.quantidade, "preco_venda": p.preco_venda, "icms": p.preco_venda * p.aliquota_icms} for p in produtos])  # Cálculo tributário simples

@app.route('/api/contas', methods=['POST'])
def add_conta():
    data = request.json
    nova = ContaFinanceira(tipo=data['tipo'], valor=data['valor'], data_vencimento=datetime.strptime(data['data_vencimento'], '%Y-%m-%d'), descricao=data['descricao'])
    db.session.add(nova)
    db.session.commit()
    return jsonify({"msg": "Conta adicionada"}), 201

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Cria tabelas no DB
    app.run(debug=True)
