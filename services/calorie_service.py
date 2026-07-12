def calculate_nutrition(food, quantity):

    calories = food.calories * quantity

    protein = food.protein * quantity

    carbs = food.carbs * quantity

    fat = food.fat * quantity


    return {
        "calories": calories,
        "protein": protein,
        "carbs": carbs,
        "fat": fat
    }