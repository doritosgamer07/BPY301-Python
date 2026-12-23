from flask import Flask, render_template, jsonify
import pandas as pd
import base64
import io
import sqlite3

from flask import Flask, render_template,jsonify,request
from matplotlib.figure import Figure

DB = "data/hies.db"
df = pd.read_csv("data/kopitiam_clean.csv")

df["year"] = df["date"].dt.year
with sqlite3.connect(DB) as con:    
    df.to_sql("hies", con, index=False, if_exists="replace")

app = Flask(__name__)


# @app.route("/")
# def home():
#     return "<h1>Hello from Flask!</h1>"

@app.route ("/state")
def state () :
    name = request.args.get ("name", "Johor")
    t = query("""SELECT year, income_mean, expenditure_mean
        FROM hies WHERE state = ? ORDER BY year""", (name, ) )
    rows = t.to_dict ("records")
    return render_template("state.html", name=name, rows=rows)

@app.route ("/about")
def about():
    return "<h1>About</h1><p>Household income in Malaysia, 2024.</p>"

@app.route ("/hello/<name>")
def hello (name):
    return f"<h1>Hello,babi {name} !</h1>"

@app.route("/double/<int:n>")
def double(n):
    return f"<p>{n} doubled in {n * 2}</p>"

@app.route("/square/<int:n>")
def square(n):
    return f"{n} squared is {n * n}"

@app.route("/add/<int:a>/<int:b>")
def add(a,b):
    return f"{a} + {b} = {a+b} "

@app.route("/ali/<name>")
def ali(name):
    return render_template("hello.html", name=name)

@app.route("/")
def home():
    return render_template("index.html")

from cleaning import clean_data

def query(sql, params=()):
    with sqlite3.connect(DB) as con:
        return pd.read_sql(sql, con, params=params)

def summary_table():
    """"2024 only: mean income, mean spending and what is left, by state."""
    latest = df[df["date"].dt.year == 2024].copy()
    latest["left_over"] = latest["income_mean"] - latest["expenditure_mean"]
    cols = ["state", "income_mean", "expenditure_mean", "left_over"]
    return latest[cols].sort_values("left_over", ascending=False)

@app.route("/summary")
def summary():
    table = summary_table()
    html_table = table.to_html(index=False)
    return render_template("summary.html", table=html_table)

@app.route("/summary2")
def summary2():
    rows = summary_table().to_dict("records")
    return render_template("summary2.html", rows=rows)

@app.route("/state/<name>")
def state(name):
    table = summary_table()
    rows = table[table["state"] == name]
    if len(rows) == 0:
        return render_template("state.html", name=name, found=False)
    rows = rows.iloc[0]
    return render_template("state.html", name=name, found=True, left=rows["left_over"])

@app.route("/api/summary")
def api_summary():
    rows = summary_table().to_dict("records")
    return jsonify(rows)