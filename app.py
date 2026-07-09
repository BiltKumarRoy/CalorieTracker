from flask import Flask, render_template, request

# Create a Flask application
app = Flask(__name__)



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




# Start the development server
if __name__ == "__main__":
    app.run(debug=True)