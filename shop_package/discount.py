# Return discounted price 
def apply_discount(price, percent):
    discounted_price = price * percent / 100
    return price - discounted_price


# Always subtract 50 from price 
def flat_discount(price):
    return price - 50