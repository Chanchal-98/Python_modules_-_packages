# Sum of all prices
def calculate_total(prices):
    return sum(prices)

# Add 5% tax
def apply_tax(price):
    tax = price * 5 / 100
    return price + tax