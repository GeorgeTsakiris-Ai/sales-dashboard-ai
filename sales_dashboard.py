import os
import pandas as pd
import matplotlib.pyplot as plt
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def load_data():
    print("Loading sales data...")
    df = pd.read_csv("sales_data.csv")
    print(f"Loaded {len(df)} months of data\n")
    return df


def create_charts(df):
    print("Creating charts...")

    # create a figure with 3 charts side by side
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle("Sales Dashboard", fontsize=16)

    # chart 1: revenue vs expenses over time
    axes[0].plot(df["month"], df["revenue"], marker="o", label="Revenue", color="green")
    axes[0].plot(df["month"], df["expenses"], marker="o", label="Expenses", color="red")
    axes[0].set_title("Revenue vs Expenses")
    axes[0].set_xlabel("Month")
    axes[0].set_ylabel("Amount (€)")
    axes[0].legend()
    axes[0].tick_params(axis="x", rotation=45)

    # chart 2: monthly profit as a bar chart
    colors = ["green" if p > 0 else "red" for p in df["profit"]]
    axes[1].bar(df["month"], df["profit"], color=colors)
    axes[1].set_title("Monthly Profit")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Profit (€)")
    axes[1].tick_params(axis="x", rotation=45)

    # chart 3: new customers per month
    axes[2].bar(df["month"], df["new_customers"], color="steelblue")
    axes[2].set_title("New Customers per Month")
    axes[2].set_xlabel("Month")
    axes[2].set_ylabel("Customers")
    axes[2].tick_params(axis="x", rotation=45)

    # save the chart as an image file
    plt.tight_layout()
    plt.savefig("sales_charts.png", dpi=150)
    plt.close()

    print("Charts saved to sales_charts.png\n")


def get_ai_insights(df):
    print("Asking OpenAI for insights...")

    # convert the dataframe to a simple text format to send to the API
    data_text = df.to_string(index=False)

    prompt = f"""
You are a business analyst. Here is a company's monthly sales data for the year:

{data_text}

Please provide:
1. The overall trend — is the business growing, declining, or flat?
2. The best and worst performing months and why they might differ
3. One concern or risk you notice in the data
4. One concrete recommendation for next year

Keep it short — 4 bullet points max.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )

    return response.choices[0].message.content.strip()


def print_summary(df):
    # calculate and print some basic stats
    total_revenue = df["revenue"].sum()
    total_profit = df["profit"].sum()
    best_month = df.loc[df["profit"].idxmax(), "month"]
    worst_month = df.loc[df["profit"].idxmin(), "month"]
    total_customers = df["new_customers"].sum()

    print("=== Year Summary ===")
    print(f"Total Revenue:   €{total_revenue:,}")
    print(f"Total Profit:    €{total_profit:,}")
    print(f"Best Month:      {best_month}")
    print(f"Worst Month:     {worst_month}")
    print(f"New Customers:   {total_customers}")
    print()


def main():
    print("=== Sales Dashboard + AI Insights ===\n")

    # load the data
    df = load_data()

    # print summary stats
    print_summary(df)

    # create the charts
    create_charts(df)

    # get ai analysis
    insights = get_ai_insights(df)

    print("=== AI Insights ===")
    print(insights)

    # save insights to a text file
    with open("insights.txt", "w") as f:
        f.write(insights)
    print("\nInsights saved to insights.txt")


main()
