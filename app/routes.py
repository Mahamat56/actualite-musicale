from flask import render_template, request, redirect, url_for, flash
from app import app, db
from app.models import Actualite, Concert, Categorie
from app.forms import CommentaireForm

@app.route('/')
def index():
    # Affiche les X dernières actus et les prochains concerts [cite: 20]
    actus = Actualite.query.order_by(Actualite.date_publi.desc()).limit(3).all()
    concerts = Concert.query.filter(Concert.date_evenement >= datetime.now()).limit(3).all()
    return render_template('index.html', actus=actus, concerts=concerts)

@app.route('/concerts')
def concerts():
    # Système de filtrage par lieu ou catégorie [cite: 15]
    lieu = request.args.get('lieu')
    query = Concert.query
    if lieu:
        query = query.filter(Concert.lieu.ilike(f'%{lieu}%'))
    liste_concerts = query.all()
    return render_template('concerts.html', concerts=liste_concerts)