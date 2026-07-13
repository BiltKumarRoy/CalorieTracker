from datetime import datetime

from services.calorie_service import calculate_nutrition, calculate_daily_calories

from flask import Flask, render_template, request, redirect, url_for

from werkzeug.security import generate_password_hash, check_password_hash

from database.db import db

from models.user_profile import UserProfile

from models.user import User

from models.food import Food

from models.weight_entry import WeightEntry

from services.progress_service import calculate_weight_progress




from services.food_service import get_all_foods, add_food as create_food

from models.calorie_entry import CalorieEntry

from flask_login import LoginManager, login_user, logout_user, login_required, current_user

# Create a Flask application
app = Flask(__name__)

app.secret_key = "calorie_tracker_secret_key_2026"

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()



# Define the home page route 
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")




@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"].strip()

        email = request.form["email"].strip()

        password = request.form["password"]


        if not username:
            return "Username cannot be empty"


        if not email:
            return "Email cannot be empty"


        if not password:
            return "Password cannot be empty"


        password_hash = generate_password_hash(password)


        new_user = User(
            username=username,
            email=email,
            password_hash=password_hash
        )


        db.session.add(new_user)

        db.session.commit()


        return redirect(url_for("login"))


    return render_template("signup.html")






@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"].strip()

        password = request.form["password"]


        user = User.query.filter_by(
            email=email
        ).first()


        if user and check_password_hash(
            user.password_hash,
            password
        ):

            login_user(user)

            return redirect(url_for("dashboard"))


        return "Invalid email or password"


    return render_template("login.html")



@app.route("/logout")
def logout():

    logout_user()

    return redirect(url_for("home"))



@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404



@app.route("/foods")
@login_required
def foods():

    food_items = get_all_foods()

    return render_template(
        "foods.html",
        foods=food_items
    )




@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))






@app.route("/add-entry", methods=["GET", "POST"])
@login_required
def add_entry():

    foods = Food.query.all()

    if request.method == "POST":

        food_id = request.form["food_id"]

        meal_type = request.form["meal_type"]

        quantity = float(request.form["quantity"])

        if quantity <= 0:
            return "Quantity must be greater than zero"


    
        food = Food.query.get(food_id)
        if not food:
            return "Food not found"


        nutrition = calculate_nutrition(
            food,
            quantity
        )

        calories = nutrition["calories"]

        protein = nutrition["protein"]

        carbs = nutrition["carbs"]

        fat = nutrition["fat"]

        


        entry = CalorieEntry(

            user_id=current_user.id,

            food_id=food.id,

            meal_type=meal_type,

            quantity=quantity,

            calories_consumed=calories,

            protein_consumed=protein,

            carbs_consumed=carbs,

            fat_consumed=fat,

            date=datetime.today().date()

        )


        db.session.add(entry)

        db.session.commit()


        return redirect(url_for("home"))


    return render_template(
        "add_entry.html",
        foods=foods
    )


@app.route("/add-food", methods=["GET", "POST"])
@login_required
def add_food():

    if request.method == "POST":

        name = request.form["name"].strip()

        calories = request.form["calories"]

        category = request.form["category"].strip()


        create_food(
            name,
            int(calories),
            category,
            current_user.id
        )

        return redirect("/foods")


    return render_template("add_food.html")



@app.route("/dashboard")
@login_required
def dashboard():

    today = datetime.today().date()

    entries = CalorieEntry.query.filter_by(
        user_id=current_user.id,
        date=today
    ).all()


    total_calories = sum(
        entry.calories_consumed
        for entry in entries
    )


    total_protein = sum(
        entry.protein_consumed
        for entry in entries
    )


    total_carbs = sum(
        entry.carbs_consumed
        for entry in entries
    )


    total_fat = sum(
        entry.fat_consumed
        for entry in entries
    )


    daily_target = None
    if current_user.profile:
        daily_target = calculate_daily_calories(
        current_user.profile
    )



    profile = current_user.profile


    return render_template(
    "dashboard.html",
    entries=entries,
    total_calories=total_calories,
    total_protein=total_protein,
    total_carbs=total_carbs,
    total_fat=total_fat,
    daily_target=daily_target,
    profile=profile
)





@app.route("/weight/add", methods=["GET", "POST"])
@login_required
def add_weight():

    if request.method == "POST":

        weight = request.form["weight"]

        entry = WeightEntry(
            user_id=current_user.id,
            weight=float(weight),
            date=datetime.utcnow().date()
        )

        db.session.add(entry)

        db.session.commit()

        return redirect(url_for("weight_history"))


    return render_template("add_weight.html")




@app.route("/weight-history")
@login_required
def weight_history():

    entries = WeightEntry.query.filter_by(
        user_id=current_user.id
    ).order_by(
        WeightEntry.date.desc()
    ).all()


    return render_template(
        "weight_history.html",
        entries=entries
    )


@app.route("/history")
@login_required
def history():

    entries = CalorieEntry.query.filter_by(
        user_id=current_user.id
    ).order_by(
        CalorieEntry.date.desc()
    ).all()


    return render_template(
        "history.html",
        entries=entries
    )



@app.route("/profile")
@login_required
def profile():

    profile = current_user.profile

    return render_template(
        "profile.html",
        profile=profile
    )


@app.route("/profile/edit", methods=["GET", "POST"])
@login_required
def edit_profile():

    if request.method == "POST":

        age = request.form["age"]

        height = request.form["height"]

        activity_level = request.form["activity_level"]

        goal_type = request.form["goal_type"]

        goal_weight = request.form["goal_weight"]


        if current_user.profile:

            profile = current_user.profile

            profile.age = int(age)
            profile.height = float(height)
            profile.activity_level = activity_level
            profile.goal_type = goal_type
            profile.goal_weight = float(goal_weight)

        else:

            profile = UserProfile(
                user_id=current_user.id,
                age=int(age),
                height=float(height),
                activity_level=activity_level,
                goal_type=goal_type,
                goal_weight=float(goal_weight)
            )

            db.session.add(profile)


        db.session.commit()


        return redirect(url_for("profile"))


    return render_template(
        "edit_profile.html",
        profile=current_user.profile
    )


@app.route("/delete-entry/<int:id>")
@login_required
def delete_entry(id):

    entry = CalorieEntry.query.get_or_404(id)

    if entry.user_id != current_user.id:
        return "Unauthorized"


    db.session.delete(entry)

    db.session.commit()


    return redirect(url_for("history"))



@app.route("/edit-entry/<int:id>", methods=["GET", "POST"])
@login_required
def edit_entry(id):

    entry = CalorieEntry.query.get_or_404(id)


    if entry.user_id != current_user.id:
        return "Unauthorized"


    if request.method == "POST":

        quantity = float(request.form["quantity"])


        food = entry.food


        nutrition = calculate_nutrition(
            food,
            quantity
        )


        entry.quantity = quantity

        entry.calories_consumed = nutrition["calories"]

        entry.protein_consumed = nutrition["protein"]

        entry.carbs_consumed = nutrition["carbs"]

        entry.fat_consumed = nutrition["fat"]


        db.session.commit()


        return redirect(url_for("history"))


    return render_template(
        "edit_entry.html",
        entry=entry
    )

# Start the development server
if __name__ == "__main__":
    app.run(debug=True)