from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Modelo da tabela Processo
class Processo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    numero_processo = db.Column(db.String(50), nullable=False)
    data_publicacao = db.Column(db.String(20), nullable=False)
    prazo_final = db.Column(db.String(20), nullable=False)

# Rota principal
@app.route('/')
def home():
    processos = Processo.query.all()
    return render_template('index.html', processos=processos)

# Adicionar registro
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        novo = Processo(
            nome=request.form['nome'],
            numero_processo=request.form['numero_processo'],
            data_publicacao=request.form['data_publicacao'],
            prazo_final=request.form['prazo_final']
        )
        db.session.add(novo)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('add.html')

# Editar registro
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    processo = Processo.query.get_or_404(id)
    if request.method == 'POST':
        processo.nome = request.form['nome']
        processo.numero_processo = request.form['numero_processo']
        processo.data_publicacao = request.form['data_publicacao']
        processo.prazo_final = request.form['prazo_final']
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('edit.html', processo=processo)

# Excluir registro
@app.route('/delete/<int:id>')
def delete(id):
    processo = Processo.query.get_or_404(id)
    db.session.delete(processo)
    db.session.commit()
    return redirect(url_for('home'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(host='0.0.0.0', port=5000)