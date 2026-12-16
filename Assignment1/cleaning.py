import pandas as pd

def clean_births(path):
    df = pd.read_csv(path)
    df = df.copy()
    df["state"] = df["state"].str.strip()
    df["year"] = pd.to_datetime(df["date"]).dt.year
    df = df.rename(columns={"abs": "births", "rate": "dosm_birth_rate"})
    df = df[["state", "year", "births", "dosm_birth_rate"]]
    df = df.sort_values(["state", "year"]).reset_index(drop=True)
    return df


def clean_population(path):
    df = pd.read_csv(path)
    df = df.copy()
    df["state"] = df["state"].str.strip()
    df = df[(df["sex"] == "both") & (df["age"] == "overall") & (df["ethnicity"] == "overall")]
    df["year"] = pd.to_datetime(df["date"]).dt.year
    df["population"] = df["population"] * 1000
    df = df[["state", "year", "population"]]
    df = df.sort_values(["state", "year"]).reset_index(drop=True)
    return df
