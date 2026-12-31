import pandas as pd
from flask import Flask, render_template, jsonify

app = Flask(__name__)
df = pd.read_csv("data/kopitiam_clean.csv")
OUTLETS = ["SS2", "Bangsar", "Cheras"]


def outlet_summary():
    """One row per outlet: outlet, days, total_cups, median_cups, max_cups.

    Sorted by total_cups, biggest first.
    """
    summary = (
        df.groupby("outlet")["cups"]
        .agg(days="count", total_cups="sum", median_cups="median", max_cups="max")
        .reset_index()
        .sort_values("total_cups", ascending=False)
    )
    return summary


@app.route("/")
def home():
    return render_template("home.html", outlets=OUTLETS)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/outlet/<name>")
def outlet(name):
    sub = df[df["outlet"] == name].dropna(subset=["cups"])
    if sub.empty:
        return render_template("outlet.html", name=name, found=False)
    median_cups = sub["cups"].median()
    best_row = sub.loc[sub["cups"].idxmax()]
    return render_template(
        "outlet.html",
        name=name,
        found=True,
        median_cups=median_cups,
        best_date=best_row["date"],
        best_cups=best_row["cups"],
    )


@app.route("/summary")
def summary():
    rows = outlet_summary().to_dict("records")
    return render_template("summary.html", rows=rows)


@app.route("/api/summary")
def api_summary():
    rows = outlet_summary().to_dict("records")
    return jsonify(rows)
