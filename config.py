import os

class Config:
    # Clé secrète pour Flask-WTF 
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'votre_cle_secrete_tres_longue'
    # Configuration MariaDB : mysql+pymysql://user:password@host/dbname 
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://flaskuser:flaskpass@localhost/actualite"
    SQLALCHEMY_TRACK_MODIFICATIONS = False