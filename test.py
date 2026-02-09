import pandas as pd

file_path = r'C:/Users/fraga/OneDrive/Documents/GitHub/Transactions/balance_history.csv'

df = pd.read_csv(file_path)

#errors='coerce' converts invalid parsing to NaN ionstead of creating an error, then the next section of code removes those NaN values
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
df["Net"] = pd.to_numeric(df["Net"], errors="coerce")

#removes the rows with NaN values in the specified columns
df = df.dropna(subset=["Amount", "Net"])

total_amount = df["Amount"].sum()
total_net = df["Net"].sum()

paid_in = df[df["Amount"] > 0]["Amount"].sum()
withdrawn = df[df["Amount"] < 0]["Amount"].sum() * -1

# .2f limits to 2 decimal places
# f strings allow for embedding expressions inside string literals-inserted at runtime
print(f"Total Amount: ${total_amount:,.2f}")
print(f"Total Net: ${total_net:,.2f}")
print(f"Total Paid In: ${paid_in:,.2f}")
print(f"Total Withdrawn: ${withdrawn:,.2f}")
