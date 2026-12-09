class Store:
    """Class representing a store"""
    def __init__(self, products):
        self.products = products

    def add_product(self, product):
        """Adds product to shopping list"""
        self.products.append(product)

    def remove_product(self, product):
        """Removes product from shopping list"""
        self.products.remove(product)

    def get_total_quantity(self):
        """Gets total quantity of all products in stor"""
        total = 0
        for product in self.products:
            total += product.quantity
        return total

    def get_all_products(self):
        """Gets all products in store"""
        return [product for product in self.products if product.is_active]

    @staticmethod
    def order(shopping_list):
        """Orders shopping list"""
        total_price = 0
        for product, quantity in shopping_list:
            total_price += quantity * product.price
            product.buy(quantity)
        return total_price
