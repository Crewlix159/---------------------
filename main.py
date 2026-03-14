from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'my_top_secret_123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(100), nullable=False)
    
    def __repr__(self):
        return f"<User {self.id}>"

class Comments(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_email = db.Column(db.String(100), nullable=False)
    comment = db.Column(db.Text, nullable=False)
    date_time = db.Column(db.String, nullable=False)
    #Запуск страницы с контентом
@app.route('/', methods=['GET','POST'])
def login():
    error = ''
    session["user_email"] = None
    if request.method == 'POST':
        form_login = request.form['email']
        form_password = request.form['password']
            
        #Задание №4. Реализовать проверку пользователей
        users = User.query.all()
        for user in users:
            if form_login == user.user_email and form_password == user.password:
                session["user_email"] = user.user_email
                return redirect("index")
        error="Неверный логин"
        return render_template("login.html", error=error)
   
   
    else:
        return render_template('login.html')


@app.route('/reg', methods=['GET','POST'])
def reg():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        user = User(user_email=email, password=password)
        db.session.add(user)
        db.session.commit()
        
        return redirect('/')  
    
    else:    
        return render_template('registration.html')

@app.route('/index')
def main_page():
    return render_template("index.html")

@app.route('/community', methods=['GET','POST'])
def community():
    if request.method == 'POST':
        message = request.form['messageInput']
        
        comment = Comments(user_email=session["user_email"], comment=message, date_time = datetime.now())
        db.session.add(comment)
        db.session.commit()
    data = Comments.query.all()
    return render_template('community.html', data=data, email=session["user_email"])

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)