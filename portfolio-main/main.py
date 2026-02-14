#Импорт
from flask import Flask, render_template,request, redirect
from flask_sqlalchemy import SQLAlchemy
from flask import Flask, render_template, request, redirect, session



app = Flask(__name__)
#Задаем секретный ключ для работы session
app.secret_key = 'my_top_secret_123'
#Подключение SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
#Создание db
db = SQLAlchemy(app)
class Card(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    #Текст
    text = db.Column(db.Text, nullable=False)
    #email владельца карточки
    email = db.Column(db.String(100), nullable=False)
    def __repr__(self):
        return f'<Card {self.id}>'
#Запуск страницы с контентом
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/',methods = ['POST','GET'])
def process_form():
    if request.method == 'POST':
        if 'email' in request.form and 'text' in request.form:
            email = request.form['email']
            text = request.form['text']
            card = Card(email=email,text=text)
            db.session.add(card)
            db.session.commit()
            return render_template('index.html')
        else:
            button_python = request.form.get('button_python')
            button_discord= request.form.get('button_discord')
            button_html = request.form.get('button_html')
            button_db = request.form.get('button_db')
            return render_template('index.html', button_python=button_python, button_db=button_db,button_html=button_html,button_discord=button_discord)
    
if __name__ == "__main__":
    app.run(debug=True)


