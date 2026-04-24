from flask import Flask, render_template, redirect, url_for, request, flash
from config import Config
from models import db, Concert, Actualite, User
from forms import LoginForm, ReservationForm

from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    login_required,
    logout_user,
    current_user
)

# ---------------- APP INIT ----------------
app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# ---------------- LOGIN MANAGER ----------------
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    print("🔍 Loading user:", user_id)
    return User.query.get(int(user_id))


# ---------------- HOME ----------------
@app.route('/')
def index():
    concerts = Concert.query.limit(5).all()
    actualites = Actualite.query.limit(5).all()
    return render_template('index.html', concerts=concerts, actualites=actualites)


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            print("✅ Login success")
            return redirect(url_for("index"))

        print("❌ Login failed")
        return redirect(url_for("login"))

    return render_template("login.html")


# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if User.query.filter_by(username=username).first():
            flash("Utilisateur déjà existant")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)

        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()

        print("✅ User created")
        return redirect(url_for("login"))

    return render_template("register.html")


# ---------------- LOGOUT ----------------
@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("index"))


@app.route('/concerts')
def concerts():
    concerts = Concert.query.all()
    return render_template('concerts.html', concerts=concerts)


@app.route("/add_concert", methods=["GET", "POST"])
def add_concert():

    if request.method == "POST":

        titre = request.form["titre"]
        lieu = request.form["lieu"]
        date = request.form["date"]
        image = request.form["image"]

        new_concert = Concert(
            titre=titre,
            lieu=lieu,
            date=date,
            image=image
        )

        db.session.add(new_concert)
        db.session.commit()

        print("🎤 Concert ajouté")

        return redirect("/concerts")

    return render_template("add_concert.html")


@app.route("/concert/edit/<int:id>", methods=["GET", "POST"])
def edit_concert(id):
    concert = Concert.query.get_or_404(id)

    if request.method == "POST":

        concert.titre = request.form["titre"]
        concert.lieu = request.form["lieu"]
        concert.date = request.form["date"]
        concert.image = request.form["image"]

        db.session.commit()

        print("✏️ Concert updated")
        return redirect(url_for("concerts"))

    return render_template("add_concert.html", concert=concert)


@app.route("/concert/delete/<int:id>")
def delete_concert(id):
    concert = Concert.query.get_or_404(id)

    db.session.delete(concert)
    db.session.commit()

    print("🗑️ Concert deleted")
    return redirect(url_for("concerts"))


# ---------------- ACTUALITES ----------------
@app.route('/actualites')
def actualites():
    actualites = Actualite.query.all()
    return render_template('actualites.html', actualites=actualites)


@app.route("/add_actualite", methods=["GET", "POST"])
def add_actualite():
    if request.method == "POST":
        titre = request.form["titre"]
        contenu = request.form["contenu"]

        a = Actualite(titre=titre, contenu=contenu)
        db.session.add(a)
        db.session.commit()

        return redirect("/actualites")

    return render_template("add_actualite.html")

@app.route("/actualite/edit/<int:id>", methods=["GET", "POST"])
def edit_actualite(id):
    a = Actualite.query.get_or_404(id)

    if request.method == "POST":

        a.titre = request.form["titre"]
        a.contenu = request.form["contenu"]

        db.session.commit()

        print("✏️ Actualité updated")
        return redirect(url_for("actualites"))

    return render_template("add_actualite.html", actualite=a)


@app.route("/actualite/delete/<int:id>")
def delete_actualite(id):
    a = Actualite.query.get_or_404(id)

    db.session.delete(a)
    db.session.commit()

    print("🗑️ Actualité deleted")
    return redirect(url_for("actualites"))


# ---------------- RESERVATION ----------------
@app.route("/reservation/<int:concert_id>", methods=["GET", "POST"])
def reservation(concert_id):

    concert = Concert.query.get_or_404(concert_id)
    form = ReservationForm()

    if form.validate_on_submit():
        print("🎟️ Places:", form.places.data)
        return "Réservation OK ✔️"

    return render_template("reservation.html", form=form, concert=concert)


# ---------------- RUN ----------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)