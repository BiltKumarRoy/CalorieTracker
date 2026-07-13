def calculate_daily_calories(profile):

    weight = 53
    height = profile.height
    age = profile.age


    # Basic BMR formula
    bmr = (
        10 * weight
        + 6.25 * height
        - 5 * age
        + 5
    )


    activity_multiplier = {
        "Low": 1.2,
        "Moderate": 1.55,
        "High": 1.725
    }


    calories = bmr * activity_multiplier.get(
        profile.activity_level,
        1.2
    )


    if profile.goal_type == "Weight Gain":

        calories += 400


    elif profile.goal_type == "Weight Loss":

        calories -= 400


    return int(calories)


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



def calculate_daily_calories(profile):

    weight = 53

    height = profile.height

    age = profile.age


    bmr = (
        10 * weight
        + 6.25 * height
        - 5 * age
        + 5
    )


    activity_multiplier = {
        "Low": 1.2,
        "Moderate": 1.55,
        "High": 1.725
    }


    calories = bmr * activity_multiplier.get(
        profile.activity_level,
        1.2
    )


    if profile.goal_type == "Weight Gain":

        calories += 400


    elif profile.goal_type == "Weight Loss":

        calories -= 400


    return int(calories)