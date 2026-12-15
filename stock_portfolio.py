stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 410,
    "AMZN": 175
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")
print("Available stocks and prices:", stock_prices)
print("Type 'done' when you finish entering stocks.\n")

while True:
    stock_name = input("Enter stock symbol (e.g., AAPL): ").upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found in price list. Please choose from:", list(stock_prices.keys()))
        continue

    try:
        quantity = int(input(f"Enter quantity for {stock_name}: "))
        if quantity <= 0:
            print("Please enter a positive number for quantity.")
            continue
    except ValueError:
        print("Invalid input. Please enter a whole number for quantity.")
        continue

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    print(f"{stock}: {qty} shares x ${price} = ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

save_choice = input("\nDo you want to save the summary to 'portfolio_summary.txt'? (yes/no): ").lower().strip()
if save_choice == "yes":
    with open("portfolio_summary.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("----------------------\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            file.write(f"{stock}: {qty} shares x ${price} = ${value}\n")
        file.write(f"\nTotal Investment Value: ${total_investment}\n")
    print("Saved to portfolio_summary.txt successfully!")