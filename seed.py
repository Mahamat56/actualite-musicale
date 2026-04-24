from app import app
from models import db, Concert

with app.app_context():

    c1 = Concert(
        titre="Concert Afro 2026",
        lieu="Paris",
        date="2026-06-10",
        image="https://source.unsplash.com/800x400/?concert"
    )

    c2 = Concert(
        titre="Live DJ Night",
        lieu="Lyon",
        date="2026-07-01",
        image="https://source.unsplash.com/800x400/?dj"
    )

    db.session.add(c1)
    db.session.add(c2)
    db.session.commit()

    print("🎉 Concerts ajoutés avec succès !")