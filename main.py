
from flask import Flask, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///flask.db"  #flask.db - название нашей БД from main import app, db
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(128), unique=True, nullable=False)
    uni = db.Column(db.String(64), nullable=True, default='Не указан')
    surname = db.Column(db.String(64), unique=True, nullable=False)
    home = db.Column(db.String(64), nullable=True, default='Не указан')

__table_args__ = (
        db.UniqueConstraint('name', name='uq_user_name'),
        db.UniqueConstraint('email', name='uq_user_email'),
        db.UniqueConstraint('surname', name='uq_user_surname'),
    )

@app.route('/')
def index():
    return ""

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        print("Таблицы созданы/проверены")
    app.run(debug=True)