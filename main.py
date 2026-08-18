import math_utils
from math_utils import square
import string_utils
import shop_package.discount as disc
from shop_package.billing import calculate_total, apply_tax

# Add a + b
result1 = math_utils.add(5, 9)
print("Add", result1)

# Subtract a - b
result2 = math_utils.subtract(9, 5)
print("Subtract", result2)

# Square n
result3 = square(4)
print("Square", result3)

test_text = "hello world from python"

# Capitalize word
capitalize = string_utils.capitalize_words(test_text)
print("Capitalize word: ", capitalize)

# Reverse string
reverse = string_utils.reverse_string(test_text)
print("Reverse string: ", reverse)

# Word count
word = string_utils.word_count(test_text)
print("Word count: ", word)

# Call every function inside the package
price = 1000
prices_list = [100, 200, 300]

# apply discount
apply = disc.apply_discount(price, 10)
print("Apply discount: ", apply)

# flat discount
flat = disc.flat_discount(price)
print("Flat discount: ", flat)

# Calculate total
calculate = calculate_total(prices_list)
print('Calculate total: ', calculate)

# Apply Tax
Tax = apply_tax(calculate)
print("Apply tax: ", Tax)