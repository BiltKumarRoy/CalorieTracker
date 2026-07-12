from app import app
from database.db import db
from models.food import Food


foods = [

    {
        "name": "Rice",
        "category": "Grain",
        "serving_size": "100g",
        "calories": 130,
        "protein": 2.7,
        "carbs": 28,
        "fat": 0.3
    },

    {
        "name": "Egg",
        "category": "Protein",
        "serving_size": "1 piece",
        "calories": 70,
        "protein": 6,
        "carbs": 0.6,
        "fat": 5
    },

    {
        "name": "Chicken Breast",
        "category": "Protein",
        "serving_size": "100g",
        "calories": 165,
        "protein": 31,
        "carbs": 0,
        "fat": 3.6
    },

    {
        "name": "Milk",
        "category": "Dairy",
        "serving_size": "250ml",
        "calories": 150,
        "protein": 8,
        "carbs": 12,
        "fat": 8
    },

    {
        "name": "Banana",
        "category": "Fruit",
        "serving_size": "1 piece",
        "calories": 105,
        "protein": 1.3,
        "carbs": 27,
        "fat": 0.4
    },

    {
        "name": "Apple",
        "category": "Fruit",
        "serving_size": "1 piece",
        "calories": 95,
        "protein": 0.5,
        "carbs": 25,
        "fat": 0.3
    },

    {
        "name": "Bread",
        "category": "Grain",
        "serving_size": "1 slice",
        "calories": 80,
        "protein": 3,
        "carbs": 15,
        "fat": 1
    },

    {
        "name": "Dal",
        "category": "Protein",
        "serving_size": "100g",
        "calories": 116,
        "protein": 9,
        "carbs": 20,
        "fat": 0.4
    },

    {
        "name": "Potato",
        "category": "Vegetable",
        "serving_size": "100g",
        "calories": 77,
        "protein": 2,
        "carbs": 17,
        "fat": 0.1
    }

]


with app.app_context():

    for item in foods:

        food = Food(
            name=item["name"],
            category=item["category"],
            serving_size=item["serving_size"],
            calories=item["calories"],
            protein=item["protein"],
            carbs=item["carbs"],
            fat=item["fat"]
        )

        db.session.add(food)


    db.session.commit()


print("Food data added successfully")