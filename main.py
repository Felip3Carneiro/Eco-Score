"""
TO-DO:
1. Arranjar o .cs para parar de ficar feio[x]
2. Adicionar a função de editar as anotações[x]
3. Adicionar área do quiz:
    I-Adicionar mecanismo do horário do quiz[x]
    II-Adicionar página do quiz[x]
    III-Adiconar parte do html do index para suportar esse quiz[x]
"""

# Importações
from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from perguntas import perguntas, descricao, ideia, exemplos
import random
from datetime import datetime, date, timedelta

app = Flask(__name__)

# Chave secreta para uso de session
app.secret_key = 'my_top_secret_123'

# Configuração do banco de dados
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializando o banco
db = SQLAlchemy(app)


# -------------------------|
# Tabela de Cards          |
# -------------------------|
class Card(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    subtitle = db.Column(db.String(300), nullable=False)
    text = db.Column(db.Text, nullable=False)
    user_email = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f'<Card {self.id}>'


# -------------------------|
# Cria a tabela User       |
# -------------------------|
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(100), nullable=False)
    xp = db.Column(db.Integer, nullable=False)
    ultimo_dia = db.Column(db.Date, nullable=True)
    dias = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f'<User {self.email}>'


# -------------------------|
# Cria a tabela dos quizes |
# -------------------------|
class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tema = db.Column(db.String(100), nullable=False)
    nota = db.Column(db.Integer, nullable=False)
    ideia = db.Column(db.Text, nullable=False)
    user_email = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f'<tema {self.tema}>'


# -x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-
"""!!! Não mexer não funções login e reg!!!"""


@app.route('/')
def start():
    return redirect("/about")


@app.route('/about')
def about():
    return render_template("about.html")


# Aproveite enquando elas funcionam!
# Iniciando página de conteúdo
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        form_login = request.form['email']
        form_password = request.form['password']

        users_db = User.query.all()

        for user in users_db:
            if form_login == user.email and form_password == user.password:
                session['user_email'] = user.email  # Salva o usuário  e o nome no session | # noqa: E501
                return redirect('/home')

        return render_template('login.html', error='Tente novamente, email ou senha incorretos')  # noqa: E501

    return render_template('login.html')


@app.route('/registrar', methods=['GET', 'POST'])
def reg():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        name = request.form['name']

        if User.query.filter_by(email=email).first():
            return render_template('registration.html', error="email já existente")  # noqa: E501

        # Cria o usuário
        user = User(email=email, name=name, password=password, xp=0, dias=1)  # noqa: E501
        db.session.add(user)
        db.session.commit()

        return redirect('/login')

    return render_template('registration.html')


@app.route('/logout')  # Nem tenho que explicar
def logout():
    session.clear()  # Apaga tudo do session
    return redirect('/login')


# Iniciando página de conteúdo
# (Estruturar página para também suportar forms e nível)
@app.route('/home')
def home():
    # Card
    if session.get('user_email') == "admin@admin.com":
        cards = Card.query.order_by(Card.id).all()
    else:
        cards = Card.query.filter_by(user_email=session.get('user_email')).order_by(Card.id).all()  # noqa: E501

    user = User.query.filter_by(email=session.get("user_email")).first()

    # Pega o dia
    hoje = date.today()

    # Verifica se o usuário já respondeu hoje
    if user.ultimo_dia is None:
        user.dias = 1
        pode = "Sim"

    elif user.ultimo_dia == hoje:
        pode = "Não"

    elif user.ultimo_dia == hoje - timedelta(days=1):
        pode = "Sim"

    else:
        user.dias = 1
        pode = "Sim"

    dados = {
        "email": user.email,
        "pessoa": user.name,
        "xp": user.xp,
        "dia": user.dias
    }

    # Quiz
    if session.get('user_email') == "admin@admin.com":
        quizes = Quiz.query.order_by(Quiz.id).all()
    else:
        quizes = Quiz.query.filter_by(user_email=session.get('user_email')).order_by(Quiz.id).all()  # noqa: E501

    categorias = list(perguntas.keys())
    desafio = categorias[datetime.now().weekday()]  # Legal, não é?
    descricao_des = descricao[desafio]
    exempl = random.choice(exemplos[desafio])

    imagem = "reduzir"

    return render_template(
        'home.html',
        cards=cards,
        quizes=quizes,
        dados=dados,
        desafio=desafio,
        descricao=descricao_des,
        ex=exempl,
        imagem=imagem,
        pode=pode
    )  # Assim ficou mais bonito


# Iniciando página de cartãos
@app.route('/card/<int:id>')
def card(id):
    card = Card.query.get(id)

    return render_template('card.html', card=card)


# Iniciando página de criação de cartão
@app.route('/create')
def create():
    return render_template('create_card.html')


@app.route('/delete/<int:id>')
def delete_card(id):
    # Removendo do Banco de Dados
    card = Card.query.get(id)
    db.session.delete(card)
    db.session.commit()
    return redirect('/home')


# Diario da pessoa
@app.route('/diary', methods=['GET', 'POST'])
def diary():
    if request.method == 'POST':
        title = request.form['title']
        subtitle = request.form['subtitle']
        text = request.form['text']

        card = Card(title=title, subtitle=subtitle, text=text, user_email=session.get('user_email'))  # noqa: E501

        db.session.add(card)
        db.session.commit()
        return redirect('/home')
    else:
        return render_template('create_card.html')


# Questionário diário
@app.route('/questions/<string:tema>', methods=['GET', 'POST'])
def questions(tema):

    if request.method == 'POST':
        form = request.form  # Pega todos os valores
        final = [int(valor) for valor in form.values()]
        nota = sum(final) / len(final)  # Média para gerar um resuldado até 10

        nota = round(nota)
        if nota < 5:
            nivel = "baixo"

        elif nota >= 5 and nota <= 7:
            nivel = "medio"

        elif nota > 7:
            nivel = "alto"

        quiz = Quiz(tema=tema, nota=nota, ideia=ideia[tema][nivel], user_email=session.get("user_email"))  # Jesus cristo | # noqa: E501
        # Lembrar de adicionar cor específica a partir da nota

        db.session.add(quiz)  # Adiciona os dados do quiz

        usuario = User.query.filter_by(email=session.get("user_email")).first()  # Atualiza para o user ganhar +10 xp | # noqa: E501
        usuario.xp += 10
        usuario.dias += 1

        hoje = date.today()
        usuario.ultimo_dia = hoje

        db.session.commit()
        return redirect('/home')

    else:
        return render_template(
            'questions.html',
            perguntas=perguntas[tema],
            tema=tema,
            # descricao=descricao[tema]
        )


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
