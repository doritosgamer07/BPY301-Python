"""Lab Exercise 9 · The kopitiam web app.

Run it from inside the kopitiam_app folder:
    uv run flask --app app run --debug

Fill in every TODO. Check your work with:
    uv run python check_lab9.py
"""



app = Flask(__name__)
   # the Lab 8 data, already cleaned
OUTLETS = ["SS2", "Bangsar", "Cheras"]


def outlet_summary():
    """One row per outlet: outlet, days, total_cups, median_cups, max_cups.

    Sorted by total_cups, biggest first.
    """
    # TODO Part C
    pass

def query(sql, params=()):
    with sqlite3.connect(DB) as con:
        return pd.read_sql(sql, con, params=params)

# TODO Part A: a route for "/" that shows home.html


# TODO Part A: a route for "/about" that shows about.html


# TODO Part B: a route for "/outlet/<name>" that shows outlet.html


# TODO Part C: a route for "/summary" that shows summary.html


# TODO Part D: a route for "/api/summary" that returns outlet_summary() as JSON
