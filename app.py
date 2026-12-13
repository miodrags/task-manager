from flask import Flask

app = Flask(__name__)

@app.route("/about")
def about():
    return "This is my first Flask app."
@app.route("/")
def home():
    return "Hello, task manager!"


if __name__ == "__main__":
    app.run(debug=True)