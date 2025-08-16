from flask import Flask

app = Flask(__name__)

@app.route("/")
def MyHome():
    return "This is the Homepage for my website.<h1> MY WEBSITE </h1>"

@app.route("/<name>")
def userpage(name):
    return f"Hi {name}!"
if __name__ == "__main__":
    app.run()