products = ["Table", "CHAIR", "Desk", "SHELF"]
lowercase_products = list(map(lambda x: x.lower(), products))
print(lowercase_products)

numbers = [34, -2, 0, 39, -8, 42, -99]
positive_numbers = list(filter(lambda x: x > 0, numbers))
print(positive_numbers)

string_numbers = ["4", "11", "-20", "39", "0"]
integers = list(map(lambda x: int(x), string_numbers))
print(integers)
