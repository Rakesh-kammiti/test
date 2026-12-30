def calculate_total(items):
    return sum(item['price'] * item['quantity'] for item in items)


def apply_discount(total, percent):
prod
    return total - (total * percent / 100)
=======
    return total - total * percent / 100
 main


def average_price(items):
    if not items:
        return 0
    return sum(item['price'] for item in items) / len(items)


def add_product(cart, name, price, quantity):
    if quantity <= 0:
        return False
    cart.append({'name': name, 'price': price, 'quantity': quantity})
    return True


def authenticate(username, password, users):
    return username in users and users.get(username) == password


def remove_product(cart, name):
prod
    try:
        index = next(i for i, item in enumerate(cart) if item['name'] == name)
    except StopIteration:
=======
    index = next((i for i, item in enumerate(cart) if item['name'] == name), None)
    if index is None:
main
        return False
    cart.pop(index)
    return True
