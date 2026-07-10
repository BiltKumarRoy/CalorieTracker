from flask import Flask, render_template, request, redirect, url_for

from werkzeug.security import generate_password_hash, check_password_hash

from database.db import db

from models.user import User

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

            return "Login successful"


        return "Invalid email or password"


    return render_template("login.html")



@app.route("/logout")
def logout():

    logout_user()

    return redirect(url_for("home"))



@app.route("/profile")
@login_required
def profile():

    food_count = len(current_user.foods)

    return render_template(
        "profile.html",
        food_count=food_count
    )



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






@app.route("/add-food", methods=["GET", "POST"])
@login_required
def add_food():

    if request.method == "POST":

        name = request.form["name"].strip()

        calories = request.form["calories"]

        category = request.form["category"].strip()


        if not name:
            return "Food name cannot be empty"


        if int(calories) <= 0:
            return "Calories must be greater than zero"


        if not category:
            return "Category cannot be empty"


        create_food(
             name,
            int(calories),
            category,
            current_user.id
        )
        return redirect("/foods")


    return render_template("add_food.html")

    


# Start the development server
if __name__ == "__main__":
    app.run(debug=True)