# Sales Dashboard + AI Insights

A Python script that loads a year of sales data, generates 3 charts, and uses OpenAI to write a business analysis of the results.

I built this to practice data visualization with matplotlib and to see how you can combine charts with AI-generated insights — instead of just looking at numbers, you get an actual written analysis.

## What it does

1. Loads sales data from a CSV file (revenue, expenses, profit, customers per month)
2. Creates 3 charts: Revenue vs Expenses, Monthly Profit, and New Customers
3. Saves the charts as a PNG image
4. Sends the data to GPT and gets back a written business analysis
5. Saves the insights to a text file

## How to run it

1. Install requirements:
```
pip install -r requirements.txt
```

2. Set your OpenAI API key:
```
export OPENAI_API_KEY="your-key-here"
```

3. Run it:
```
python sales_dashboard.py
```

## Output files

- `sales_charts.png` — the 3 charts as an image
- `insights.txt` — the AI-written business analysis

## Example AI output

```
- Overall trend: Strong growth trajectory, revenue nearly doubled from Jan to Dec
- Best month: December (€14,000 profit), worst: March (€2,000) — likely seasonal
- Concern: Expenses are growing almost as fast as revenue, which could squeeze margins
- Recommendation: Focus on reducing operational costs in Q1 which historically underperforms
```

## Stack

- Python
- pandas (data loading and analysis)
- matplotlib (charts and visualization)
- OpenAI API (gpt-4o-mini)
