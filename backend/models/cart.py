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