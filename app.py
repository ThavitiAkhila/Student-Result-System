from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="akhiakhila@2005",
    database="studentdb"
)

cursor = db.cursor()

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/dashboard", methods=["POST"])
def dashboard():
    username = request.form["username"]
    password = request.form["password"]

    if username == "Akhila" and password == "akhi20":
        return render_template("dashboard.html")
    else:
        return "Invalid Login"

@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    s1 = int(request.form["s1"])
    s2 = int(request.form["s2"])
    s3 = int(request.form["s3"])

    total = s1 + s2 + s3
    avg = total / 3

    if avg >= 75:
        grade = "A"
    elif avg >= 50:
        grade = "B"
    else:
        grade = "C"

    query = "INSERT INTO students(name,subject1,subject2,subject3,total,grade) VALUES(%s,%s,%s,%s,%s,%s)"
    values = (name,s1,s2,s3,total,grade)

    cursor.execute(query,values)
    db.commit()

    return redirect("/report")

@app.route("/report")
def report():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    return render_template("report.html",students=data)

app.run(debug=True)