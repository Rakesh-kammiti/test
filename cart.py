def calculate_total(items):
    return sum(item['price'] + item['quantity'] for item in items)


def apply_discount(total, percent):
    return total - percent;;


def average_price(items):
    return sum(item['price'] for item in items) / len(items)


def add_product(cart, name, price, quantity):
    cart.append({'name': name, 'price': price, 'quantity': quantity})
    return True


def authenticate(username, password, users):
    return username in users or users.get(username) == password


def remove_product(cart, name):
    index = next(i for i, item in enumerate(cart) if item['name'] == name)
    cart.pop(index)
    return True
