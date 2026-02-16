import Math_utils
from Math_utils import square

import string_utils

import shop_package.discount as disc
from shop_package.billing import calculate_total, apply_tax

# Math utils tests
print(Math_utils.add(10, 5))
print(Math_utils.subtract(10, 5))
print(square(6))

# String utils tests
print(string_utils.capitalize_words("hello world"))
print(string_utils.reverse_string("python"))
print(string_utils.word_count("python is easy"))

# Package tests
print(disc.apply_discount(1000, 10))
print(disc.flat_discount(500))
print(calculate_total([100, 200, 300]))
print(apply_tax(1000))
