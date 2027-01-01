# Test CodeAssist automatic pull request workflow
#Select Create a new branch for this commit and start a pull request.
def calculate_total(items):
    return sum(item['price'] * item['quantity'] for item in items)


def apply_discount(total, percent):
    return total - (total * percent / 100)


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
    try:
        index = next(i for i, item in enumerate(cart) if item['name'] == name)
    except StopIteration:
        return False
    cart.pop(index)
    return True

