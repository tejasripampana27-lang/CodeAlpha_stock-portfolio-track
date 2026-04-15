stocks_data = {
    "TCS": 3900,
    "INFY": 1500,
    "RELIANCE": 2800,
    "WIPRO": 520,
    "HDFCBANK": 1650,
    "ADANIENT": 3100,
    "KOTAKBANK": 1800,
    "TECHM": 1300
}

total_value = 0
portfolio = {}

print("📊 Stock Portfolio Manager")
print("Available stocks:", list(stocks_data.keys()))

while True:
    user_stock = input("Enter stock name (or 'done' to finish): ").upper()
    
    if user_stock == "DONE":
        break
    
    if user_stock not in stocks_data:
        print("❌ Invalid stock! Please choose from the list.")
        continue
    
    shares = int(input("Enter number of shares: "))
    stock_price = stocks_data[user_stock]
    stock_total = shares * stock_price
    
    total_value += stock_total
    portfolio[user_stock] = portfolio.get(user_stock, 0) + shares
    
    print(f"✅ {user_stock}: {shares} shares added (₹{stock_total})")

print("\n" + "="*40)
print(f"💰 Total Portfolio Value: ₹{total_value}")
print("="*40)

with open("portfolio.txt", "w") as f:
    f.write("Stock Portfolio Report\n")
    f.write("="*40 + "\n")
    
    for stock, qty in portfolio.items():
        price = stocks_data[stock]
        f.write(f"{stock} - {qty} shares @ ₹{price}\n")
    
    f.write("\n" + "="*40 + "\n")
    f.write(f"Total Investment: ₹{total_value}\n")

print("📁 Portfolio saved to portfolio.txt")