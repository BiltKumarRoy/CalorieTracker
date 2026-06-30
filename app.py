from flask import Flask, render_template

# Create a Flask application
app = Flask(__name__)

# Define the home page route
@app.route("/")
def home():
    return render_template("index.html")

# Start the development server
if __name__ == "__main__":
    app.run(debug=True)