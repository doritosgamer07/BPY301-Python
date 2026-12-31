import base64
import io
import pandas as pd
from flask import Flask, render_template, request, jsonify
from matplotlib.figure import Figure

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


def chart_png(sub, title):
    fig = Figure(figsize=(7, 3.5))
    ax = fig.subplots()
    ax.plot(sub["date"], sub["cups"])
    ax.set_title(title)
    ax.set_xlabel("Date")
    ax.set_ylabel("Cups Sold (cups)")
    ax.set_ylim(0, sub["cups"].max() * 1.1)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight")
    return base64.b64encode(buf.getvalue()).decode()


@app.route("/")
def home():
    return render_template("home.html", outlets=OUTLETS)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/outlet")
def outlet():
    name = request.args.get("name", "SS2")
    sub = df[df["outlet"] == name].dropna(subset=["cups"]).sort_values("date")
    if sub.empty:
        return render_template("outlet.html", name=name, found=False, outlets=OUTLETS), 404
    chart = chart_png(sub, f"{name}: Daily Cups Sold")
    median_cups = sub["cups"].median()
    best_row = sub.loc[sub["cups"].idxmax()]
    return render_template(
        "outlet.html",
        name=name,
        found=True,
        outlets=OUTLETS,
        chart=chart,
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


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404
