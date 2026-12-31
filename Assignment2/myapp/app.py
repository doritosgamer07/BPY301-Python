"""Assignment 2: Flask Insight App.

Run it from inside the my_app folder:
    uv run flask --app app run --debug

Every route below is empty: each one says TODO and which Part of the brief it is for.
Replace the TODO line with your own code.
"""

import base64
import io
import sqlite3
from pathlib import Path
from matplotlib.figure import Figure

import pandas as pd
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

CSV = "data/a1_analysis_ready.csv"   # your own Assignment 1 table
DB = "data/a2.db"                    # made by the app every time it starts

if not Path(CSV).exists():
    raise SystemExit("Put your a1_analysis_ready.csv in the data folder, "
                     "and start the app from inside the my_app folder.")

# Runs once, when the app starts: save the CSV as the table "births" in SQLite.
df = pd.read_csv(CSV)
with sqlite3.connect(DB) as con:
    df.to_sql("births", con, index=False, if_exists="replace")

# All the state names, sorted. Use it for the dropdown on /state.
STATES = sorted(df["state"].unique())


def query(sql, params=()):
    """Run one SELECT on the database and return a DataFrame.
    Example:  query("SELECT * FROM births WHERE state = ?", ("Johor",))
    """
    with sqlite3.connect(DB) as con:
        return pd.read_sql(sql, con, params=params)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/conclusion")
def conclusion():
    return render_template("conclusion.html")


def get_summary_df():  
    t = query("SELECT state, year, births FROM births WHERE year IN (2019, 2025)")  # AI
    b19 = t[t["year"] == 2019][["state", "births"]].rename(columns={"births": "births_2019"})  # AI
    b25 = t[t["year"] == 2025][["state", "births"]].rename(columns={"births": "births_2025"})  # AI
    s = pd.merge(b19, b25, on="state")  # AI
    s["pct_change"] = ((s["births_2025"] - s["births_2019"]) / s["births_2019"]) * 100  # AI
    s = s.sort_values("pct_change").reset_index(drop=True)  
    return s  


@app.route("/summary")
def summary():
    s = get_summary_df()  
    rows = s.to_dict("records")  
    return render_template("summary.html", rows=rows)  


@app.route("/state")
def state():
    name = request.args.get("name", "Johor")  
    t = query("""SELECT year, births, population, birth_rate
                 FROM births WHERE state = ? ORDER BY year""", (name,))  
    if t.empty:  
        return render_template("nodata.html", name=name), 404  
    chart = chart_png(t, f"{name}: Live Births (2000-2025)")  
    b2019 = t.loc[t["year"] == 2019, "births"].squeeze() if 2019 in t["year"].values else None  
    b2025 = t.loc[t["year"] == 2025, "births"].squeeze() if 2025 in t["year"].values else None  
    rows = t.to_dict("records")  
    return render_template("state.html", name=name, rows=rows, states=STATES, chart=chart, b2019=b2019, b2025=b2025)  


@app.route("/api/summary")
def api_summary():
    s = get_summary_df()  
    return s.to_dict("records")  


@app.errorhandler(404) 
def not_found(error):
    # TODO Part 6: show your own templates/404.html, with status 404
    return render_template("404.html"), 404




def chart_png(t, title):
    fig = Figure(figsize=(6, 3.5))  
    ax = fig.subplots()  
    ax.plot(t["year"], t["births"], marker="o", color="#DF1B27")  
    ax.set_title(title)  
    ax.set_xlabel("Year")  
    ax.set_ylabel("Live Births (people)")  
    ax.set_ylim(0, t["births"].max() * 1.1)  
    buf = io.BytesIO()  
    fig.savefig(buf, format="png", bbox_inches="tight")  
    return base64.b64encode(buf.getvalue()).decode()  