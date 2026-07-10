from database.db import db
from models.food import Food


def get_all_foods():

    return Food.query.all()



def add_food(name, calories, category):

    new_food = Food(
        name=name,
        calories=calories,
        category=category
    )

    db.session.add(new_food)

    db.session.commit()

    return new_food