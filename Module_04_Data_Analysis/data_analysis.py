from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import requests

ROOT=Path(__file__).parent
DATA=ROOT/"sample_sales.csv"
OUT=ROOT/"outputs"
OUT.mkdir(exist_ok=True)

def load_data(path=DATA):
    return pd.read_csv(path)

def clean_data(df):
    df=df.copy()
    df["date"]=pd.to_datetime(df["date"], errors="coerce")
    df["quantity"]=pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"]=pd.to_numeric(df["unit_price"], errors="coerce")
    df=df.dropna(subset=["date","quantity","unit_price"])
    df=df.drop_duplicates()
    df["revenue"]=df["quantity"]*df["unit_price"]
    return df

def analyze(df):
    print("\\n--- Summary ---")
    print(df.describe(include="all"))
    print("\\nTotal revenue:",round(df["revenue"].sum(),2))
    print("\\nRevenue by product:")
    print(df.groupby("product")["revenue"].sum().sort_values(ascending=False))
    print("\\nRevenue by region:")
    print(df.groupby("region")["revenue"].sum().sort_values(ascending=False))
    return df.groupby("product")["revenue"].sum().sort_values(ascending=False)

def charts(df):
    product=df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    product.plot(kind="bar",title="Revenue by Product",ylabel="Revenue")
    plt.tight_layout(); plt.savefig(OUT/"revenue_by_product.png"); plt.close()
    monthly=df.groupby(df["date"].dt.to_period("M"))["revenue"].sum()
    monthly.index=monthly.index.astype(str)
    monthly.plot(kind="line",marker="o",title="Monthly Revenue",ylabel="Revenue")
    plt.tight_layout(); plt.savefig(OUT/"monthly_revenue.png"); plt.close()

def fetch_api():
    try:
        response=requests.get("https://jsonplaceholder.typicode.com/posts",timeout=10)
        response.raise_for_status()
        posts=response.json()
        pd.DataFrame(posts[:10]).to_csv(OUT/"api_posts.csv",index=False)
        print("Saved first 10 JSONPlaceholder posts to outputs/api_posts.csv")
    except requests.RequestException as e:
        print("API request failed:",e)

def main():
    raw=load_data()
    print("Raw shape:",raw.shape)
    df=clean_data(raw)
    print("Clean shape:",df.shape)
    analyze(df); charts(df)
    df.to_csv(OUT/"cleaned_sales.csv",index=False)
    fetch_api()
    print("Outputs saved in:",OUT)
if __name__=="__main__": main()
