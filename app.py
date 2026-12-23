from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to shop"

@app.route("/login")
def login():
    return"Login comming soon"

@app.route("/products")
def products():
    return"Products comming soon"

@app.route("/cart")
def cart():
    return "Cart comming soon"
if __name__ == "__main__":
    app.run()

