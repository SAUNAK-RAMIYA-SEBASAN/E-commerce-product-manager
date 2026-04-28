class Customer:
    def __init__(self, id):
        self.id = id

    def info(self):
        return f"Customer id is {self.id}"


products = ["Iphone", "S26 Ultra", "S26 Ultra", "Iphone"]
cart = []


def search(product, products):
    return product in products


def add_product(product, cart):
    if search(product, products):
        cart.append(product)
    else:
        return "Product Not Found"
    return cart


def remove_product(product, cart):
    if search(product, cart):
        cart.remove(product)
    else:
        print("Item Not Found in Cart")
    return cart


def view_cart(cart):
    if cart:
        cost = []
        for pro in cart:
            cost.append(price(pro))
        return cart, cost
    else:
        return "Cart is Empty !"


def price(product):
    cost = 100 if product == "Iphone" else 150
    return cost


def pay(cart):
    if not cart:
        return "Cart is Empty !"
    products.remove(cart[0])
    return f"Payed: {(price(cart[0]) * 0.18) + (price(cart[0]) * 0.09)}", send_order()


def send_order():
    print("Order Sent Successfully !")


c1 = Customer(id=1)


while True:
    print(
        "Enter 1 to search product\nEnter 2 to add product\nEnter 3 to remove product\nEnter 4 to View Cart\nEnter 5 to Pay and Confirm Order:\nEnter 99 to Exit\nEnter your Choice:"
    )
    choice = int(input())
    match choice:
        case 1:
            print("Enter Product To Search: ")
            product = input().strip()
            print(search(product, products))
        case 2:
            print("Enter Product To Add: ")
            product = input().strip()
            cc = add_product(product, cart)
            print(f"Cart: {cc}")
        case 3:
            print("Enter Product To Remove: ")
            product = input().strip()
            cc = remove_product(product, cart)
            print(f"Cart: {cc}")
        case 4:
            print(f"Cart: {view_cart(cart)}")
        case 5:
            print(pay(cart))
        case 99:
            print("stopping")
            break
