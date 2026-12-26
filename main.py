from cart import calculate_total, apply_discount, add_product

cart = []
add_product(cart, 'Keyboard', 1000, 2)
add_product(cart, 'Mouse', 500, 1)
total = calculate_total(cart)
print('Cart total:', total)
print('After 10% discount:', apply_discount(total, 10))
