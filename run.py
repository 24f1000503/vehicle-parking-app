from flask import Flask, render_template, request, redirect

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/signup", methods = ["GET", "POST"])
def signup(): 
    if request.method =="POST":
        username = request.form["username"]
        name = request.form["name"]
        address = request.form["address"]
        pincode = request.form["pincode"]
        password = request.form["password"]
    return render_template("signup.html")

@app.route("/signin", methods=['GET', 'POST'])
def signin():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
    return render_template("signin.html")
@app.route("/")


if __name__ == "__main__":
    app.run(debug=True)
    