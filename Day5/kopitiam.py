import pandas as pd
import numpy as np

messy = pd.read_csv("kopitiam_messy.csv")

clean = {" Outlet Name": "Outlet Name"}
messy = messy.rename(columns=clean)
messy.head()

iso = pd.to_datetime(messy["Date"], format="%Y-%m-%d", errors="coerce")
dmy = pd.to_datetime(messy["Date"], format="%d-%m-%Y", errors="coerce")
messy["Date"] = iso.fillna(dmy)

messy["Outlet Name"] = messy["Outlet Name"].str.strip().str.title()
messy["Drink"] = messy["Drink"].str.strip().str.title()


money = messy["Price (RM)"].str.replace("RM", "")
messy["Price (RM)"] = pd.to_numeric(money, errors="coerce")


messy = messy.dropna(how="all")


fix = {"BANGSAR": "Bangsar", "Cheras Kopitiam": "Cheras"}
messy["Outlet Name"] = messy["Outlet Name"].replace(fix)


messy = messy.drop_duplicates()


messy["Date"] = messy["Date"].ffill()

print(messy.to_string())