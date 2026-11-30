"""
SWYNEX Technologies – Task 2: Exploratory Data Analysis
Run: python eda_analysis.py
Input: cleaned_sales_data.csv in the same folder
Outputs: eda_summary.txt and chart PNG files
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_sales_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

print("Shape:", df.shape)
print("\\nData types:\\n", df.dtypes)
print("\\nMissing values:\\n", df.isna().sum())
print("\\nNumeric summary:\\n", df[["Quantity","Unit_Price","Sales_Amount"]].describe())
print("\\nCategory sales:\\n", df.groupby("Category")["Sales_Amount"].agg(["count","sum","mean"]).sort_values("sum", ascending=False))
print("\\nProduct sales:\\n", df.groupby("Product")["Sales_Amount"].sum().sort_values(ascending=False))
print("\\nCity sales:\\n", df.groupby("City")["Sales_Amount"].sum().sort_values(ascending=False))
print("\\nChannel orders:\\n", df["Sales_Channel"].value_counts())
print("\\nOrder status:\\n", df["Order_Status"].value_counts())

monthly = df.set_index("Order_Date").resample("MS").agg(
    Orders=("Order_ID","count"), Sales=("Sales_Amount","sum")
)
print("\\nMonthly trend:\\n", monthly)

# Charts
for col, title, filename in [
    ("Category","Sales by Category","sales_by_category.png"),
    ("Product","Sales by Product","sales_by_product.png"),
    ("City","Sales by City","sales_by_city.png"),
    ("Sales_Channel","Orders by Sales Channel","orders_by_channel.png"),
    ("Order_Status","Order Status Distribution","order_status_distribution.png"),
]:
    if col in ["Sales_Channel", "Order_Status"]:
        values = df[col].value_counts()
    else:
        values = df.groupby(col)["Sales_Amount"].sum().sort_values(ascending=False)
    ax = values.plot(kind="bar", figsize=(9,5), title=title)
    ax.set_ylabel("Number of orders" if col in ["Sales_Channel", "Order_Status"] else "Sales amount (₹)")
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()

monthly["Sales"].plot(figsize=(10,5), marker="o", title="Monthly Sales Trend")
plt.ylabel("Sales amount (₹)")
plt.tight_layout()
plt.savefig("monthly_sales_trend.png", dpi=150)
plt.close()
