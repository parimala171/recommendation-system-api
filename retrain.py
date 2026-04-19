import pandas as pd
import joblib

# Load data
df = pd.read_csv("ecommerce_data.csv")

# Clean
df = df.dropna()
df = df[df['Quantity'] > 0]

# Create user-item matrix
user_item = df.pivot_table(
    index='CustomerID',
    columns='StockCode',
    values='Quantity',
    aggfunc='sum',
    fill_value=0
)

# Save matrix
joblib.dump(user_item, "model.pkl")

print("✅ Recommendation model saved")