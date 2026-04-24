from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, IntegerField
from wtforms.validators import DataRequired, Length
from wtforms import IntegerField
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, NumberRange


class CommentaireForm(FlaskForm):
    nom = StringField('Nom', validators=[DataRequired(), Length(max=50)])
    commentaire = TextAreaField('Mon commentaire', validators=[DataRequired()])
    submit = SubmitField('Envoyer')



class ReservationForm(FlaskForm):
    places = IntegerField(
        "Nombre de places",
        validators=[DataRequired(), NumberRange(min=1, max=10)]
    )

class LoginForm(FlaskForm):
    username = StringField('Nom utilisateur', validators=[DataRequired()])
    password = PasswordField('Mot de passe', validators=[DataRequired()])
    submit = SubmitField('Connexion')
