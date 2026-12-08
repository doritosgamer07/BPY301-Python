import pandas as pd
import requests as req

"""Part A"""
csv_url = "https://storage.dosm.gov.my/hies/hies_district.csv"
parquet_url = "https://storage.dosm.gov.my/hies/hies_district.parquet"
api_url = "https://api.data.gov.my/data-catalogue"
api_dataset_id = "hies_district"

csv_df = pd.read_csv(csv_url)
xl_df = pd.read_excel("hies_district.xlsx")
pq_df = pd.read_parquet(parquet_url)
res = req.get(api_url, params={"id": api_dataset_id, "limit": 1000})
api_df = pd.DataFrame(res.json())

print(csv_df.shape)
print(xl_df.shape)
print(pq_df.shape)
print(api_df.shape)

"""Part B"""
csv_df.info()
csv_df.describe()

"""Part C"""
d24 = csv_df[csv_df["date"] == "2024-01-01"].set_index("state")
y24 = csv_df["date"] == "2024-01-01"
print(d24.shape)

rich = csv_df[y24 & (csv_df["income_median"] > 9000)]
rich[["state", "district", "income_median"]]

high = d24[d24["poverty"] > 20]
print(high.loc["Sabah", "poverty"])
# high[["date", "state", "poverty"]]

d24["savings"] = d24["income_mean"] - d24["expenditure_mean"]
lowest = d24["savings"].argmin()
print(d24.iloc[lowest][["district", "savings"]])

district_counts = d24.index.value_counts()
print(district_counts)