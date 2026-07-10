from flask import Flask, render_template, request, redirect

from database.db import db

from models.user import User

from services.food_service import get_all_foods, add_food as create_food

from models.calorie_entry import CalorieEntry

# Create a Flask application
app = Flask(__name__)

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


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404



@app.route("/foods")
def foods():

    food_items = get_all_foods()

    return render_template(
        "foods.html",
        foods=food_items
    )

@app.route("/add-food", methods=["GET", "POST"])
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
            category
        )
        return redirect("/foods")


    return render_template("add_food.html")

    


# Start the development server
if __name__ == "__main__":
    app.run(debug=True)