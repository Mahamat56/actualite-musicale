from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, IntegerField
from wtforms.validators import DataRequired, Length
from wtforms import IntegerField

class CommentaireForm(FlaskForm):
    nom = StringField('Nom', validators=[DataRequired(), Length(max=50)])
    commentaire = TextAreaField('Mon commentaire', validators=[DataRequired()])
    submit = SubmitField('Envoyer')

class ReservationForm(FlaskForm):
    nb_places = IntegerField('Nombre de places', validators=[DataRequired()])
    submit = SubmitField('Réserver')
