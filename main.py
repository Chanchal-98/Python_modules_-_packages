from math_utils import square
import string_utils
import shop_package.discount as dict
from shop_package.billing import calculate_total, apply_tax

# Add a + b
result1 = (5 + 9)
print(result1)

# Subtract a - b
result2 = (9 - 5)
print(result2)

# Square n
result3 = square(4)
print(result3)

test_text = "hello world from python"

# Capitalize word
capitalize = string_utils.capitalize_word(test_text)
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
apply = dict.apply_discount(price, 10)
print("Apply discount: ", apply)

# flat discount
flat = dict.flat_discount(price)
print("Flat discount: ", flat)

# Calculate total
calculate = calculate_total(prices_list)
print('Calculate total: ', calculate)

# Apply Tax
Tax = apply_tax(calculate)
print("Apply tax: ", Tax)