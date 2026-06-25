import pandas as pd

# Load Dataset
df = pd.read_excel(r"C:\Users\SRI HARSHITHA\Downloads\Dataset for Data Analytics.xlsx")

# Display first 5 rows
print(df.head())

# Display dataset shape
print(df.shape)

# Check missing values
print(df.isnull().sum())

# Fill missing values in CouponCode column
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

# Check missing values again
print(df.isnull().sum())

# Convert Date column to datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Feature Engineering
df["OrderMonth"] = df["Date"].dt.month
df["OrderYear"] = df["Date"].dt.year
df["PricePerItem"] = df["TotalPrice"] / df["Quantity"]

# Display updated dataset
print(df.head())

# Save cleaned dataset
df.to_excel("Cleaned_Dataset.xlsx", index=False)

print("Dataset Saved Successfully")