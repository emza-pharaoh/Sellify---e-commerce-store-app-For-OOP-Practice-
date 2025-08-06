class Product:
    def __init__(self, id, name, price, description):
        self.id = id
        self.name = name
        self.price = price
        self.description = description

class CartItem:
    def __init__(self, product, quantity=1):
        self.product = product
        self.quantity = quantity
    
    def subtotal(self):
        return self.product.price * self.quantity
    


class Cart:
    def __init__(self):
        self.items = [] #list of Cartitem Objects

    def add_product(self, product, quantity=1):
        # Check if product is already in cart
        for item in self.items:
            if item.product.id == product.id:
                item.quantity += quantity
                return
        self.items.append(CartItem(product,quantity))

    def remove_product(self, product_id):
        self.items = [item for item in self.items if self.product.id != product_id]

    def total(self):
        return sum(item.subtotal() for item in self.items)
    
    def clear(self):
        self.items = []

if __name__ == "__main__":

    green_shirt = Product(1, "Green Shirt", 299, "High Quality T-shirt 100% Cotton!")
    Orange_shirt = Product(2, "Orange Shirt", 299, "High Quality T-shirt 100% Cotton!")
    pants = Product(3, "black Pants", 699, "100% Denim durable pants!")

    cart = Cart()
    cart.add_product(green_shirt, 2)
    cart.add_product(Orange_shirt, 1)
    cart.add_product(pants, 1)

    for item in cart.items:
        print(f"{item.product.id}.{item.product.name} - {item.product.description} \n R{item.product.price}")

    print(f"Total: {cart.total()}")