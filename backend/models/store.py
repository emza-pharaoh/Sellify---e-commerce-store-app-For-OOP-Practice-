class Store:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def get_product_by_id(self, product_id):

        for p in self.products:
            if p.id == product_id:
                return p
        return None
    
    def list_products(self):

        return self.products