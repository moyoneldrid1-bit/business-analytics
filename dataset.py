import pandas as pd
import random
from datetime import datetime, timedelta

# Make sample data repeatable
random.seed(42)

# Product information
products = {
    "Rice": ("Grocery", 55),
    "Cooking Oil": ("Grocery", 95),
    "Sardines": ("Grocery", 28),
    "Instant Noodles": ("Grocery", 15),
    "Soft Drinks": ("Beverages", 25),
    "Bottled Water": ("Beverages", 18),
    "Coffee": ("Beverages", 12),
    "Shampoo": ("Personal Care", 85),
    "Laundry Detergent": ("Household", 110),
    "Dishwashing Liquid": ("Household", 45),
    "Notebook": ("School Supplies", 35),
    "Ballpen": ("School Supplies", 12)
}

regions = ["North", "South", "East", "West", "Central"]
payments = ["Cash", "GCash", "Debit Card", "Credit Card"]
customers = ["Regular", "Walk-in", "New"]

data = []

start_date = datetime(2025, 1, 1)

# Generate 500 transactions
for i in range(500):

    product = random.choice(list(products.keys()))

    category, base_price = products[product]

    quantity = random.randint(1, 8)

    unit_price = round(
        base_price * random.uniform(0.9, 1.1), 2
    )

    total_sales = round(quantity * unit_price, 2)

    order_date = start_date + timedelta(
        days=random.randint(0, 364)
    )

    data.append({
        "Order_ID": f"ORD-{i+1:04d}",
        "Date": order_date.strftime("%Y-%m-%d"),
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Region": random.choice(regions),
        "Payment_Method": random.choice(payments),
        "Customer_Type": random.choice(customers),
        "Total_Sales": total_sales
    })

# Convert to DataFrame
df = pd.DataFrame(data)

# Save CSV file
df.to_csv("sales_data_500.csv", index=False)

print("SUCCESS!")
print("500 sales records generated.")
print(df.head())
print("Total records:", len(df))