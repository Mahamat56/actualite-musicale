from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()



class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True)
    password = db.Column(db.String(255))
    password = db.Column(db.String(255))

class Concert(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(100))
    lieu = db.Column(db.String(100))
    date = db.Column(db.String(50))
    image = db.Column(db.String(255))
    description = db.Column(db.Text)
    places_disponibles = db.Column(db.Integer)


class Actualite(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(100))
    contenu = db.Column(db.Text)
    categorie = db.Column(db.String(50))


class Reservation(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    concert_id = db.Column(db.Integer, db.ForeignKey("concert.id"))

    user = db.relationship("User", backref="reservations")
    concert = db.relationship("Concert", backref="reservations")