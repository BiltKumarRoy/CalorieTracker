from app import app
from database.db import db
from models.food import Food


with app.app_context():

    rice = Food(
        name="Rice",
        calories=200,
        category="Carbs"
    )

    egg = Food(
        name="Egg",
        calories=70,
        category="Protein"
    )

    banana = Food(
        name="Banana",
        calories=90,
        category="Fruit"
    )


    db.session.add(rice)
    db.session.add(egg)
    db.session.add(banana)

    db.session.commit()


print("Food data added successfully!")