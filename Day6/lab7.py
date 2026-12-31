import pandas as pd
from sqlalchemy import create_engine

sales = pd.read_csv("outlet_sales.csv")
outlets = pd.read_csv("outlets.csv")

print("sales shape:", sales.shape)
print("outlets shape:", outlets.shape)
print("sales outlets:", sorted(sales["outlet"].unique()))
print("outlets list:", sorted(outlets["outlet"].unique()))

inner_df = pd.merge(sales, outlets, on="outlet", how="inner")
left_df = pd.merge(sales, outlets, on="outlet", how="left")
print("inner rows:", len(inner_df))
print("left rows:", len(left_df))

outer_df = pd.merge(sales, outlets, on="outlet", how="outer", indicator=True)
print(outer_df["_merge"].value_counts())
print(outer_df[outer_df["_merge"] != "both"][["outlet", "_merge"]].drop_duplicates())

sales["revenue"] = sales["cups"] * sales["price_rm"]
rev = sales.groupby("outlet")["revenue"].sum().round(2).sort_values(ascending=False)
print("\nRevenue per outlet (pandas):")
print(rev)

engine = create_engine("sqlite:///lab7.db")
sales.to_sql("sales", engine, if_exists="replace", index=False)

sql = """
SELECT outlet, ROUND(SUM(revenue), 2) AS total_revenue
FROM sales
GROUP BY outlet
ORDER BY total_revenue DESC;
"""
sql_rev = pd.read_sql(sql, engine)
print("\nRevenue per outlet (SQL):")
print(sql_rev)
