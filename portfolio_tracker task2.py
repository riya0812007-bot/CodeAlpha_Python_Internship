stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140
}

total = 0

for stock in stocks:
    quantity = int(input(f"Enter quantity of {stock}: "))
    total += stocks[stock] * quantity

print("Total Investment Value: $", total)