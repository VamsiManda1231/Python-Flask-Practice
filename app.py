from flask import Flask, render_template, request, url_for, redirect
from pymongo import MongoClient
app=Flask(__name__)


@app.route("/",methods=["GET"])
def form():
    return render_template("reg.html")

@app.route("/login",methods=["GET"])
def login():
    return render_template("login.html")

client=MongoClient("mongodb://localhost:27017/")
db=client["mydb"]
coll=db["users"]    

@app.route("/submit", methods=["POST"])
def submit():
    try:
        data = {
            "firstname": request.form["firstname"],
            "lastname": request.form["lastname"],
            "age": request.form["age"],
            "city": request.form["city"],
            "phone": request.form["phone"],
        }
        coll.insert_one(data)
        return redirect(url_for("login"))

    except Exception as e:
        return f"Registration failed: {str(e)}"
    
@app.route("/home",methods=["GET"])
def home():
     return render_template("home.html")
    
@app.route("/login", methods=["POST"])
def loginvalidation():
    
        firstname=request.form["firstname"]
        phone=request.form["phone"]
        details=coll.find_one({
         "firstname":firstname,
         "phone":phone
    })
        if details:
             return redirect(url_for("home"))
        else:
             return f"{firstname} login failed, check your credentials!"

# @app.route("/admin")
# def admin():
#     return "hello codetantra!"
# @app.route("/user/<name>")
# def hello(name):
#     if name=="admin":
#         return redirect(url_for("admin"))
#     else:
#         return name + "hello!"

# @app.route("/grade/<int:marks>")
# def grade(marks):
#     return render_template('varmarks.html',marks=marks)

if __name__=='__main__':
    app.run(debug=True)