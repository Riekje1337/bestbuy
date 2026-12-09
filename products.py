class Product:
    """Class representing a product"""
    def __init__(self, name, price, quantity):
        if not name:
            raise ValueError("Product name is required")
        if price < 0:
            raise ValueError("Product price must be positive")
        if quantity < 0:
            raise ValueError("Product quantity must be positive")
        self.name = name
        self.price = price
        self.quantity = quantity
        if quantity > 0:
            self.active = True
        else:
            self.active = False #if quantity is initially 0, product should not be active

    def get_quantity(self):
        """Gets the quantity of the product"""
        return self.quantity

    def set_quantity(self, quantity):
        """Sets the quantity of the product"""
        self.quantity = quantity
        if quantity == 0:
            self.deactivate()

    def is_active(self):
        """Checks if the product is active"""
        return self.active

    def activate(self):
        """Activates the product"""
        self.active = True

    def deactivate(self):
        """Deactivates the product"""
        self.active = False

    def show(self):
        """Prints the products details"""
        print(f'{self.name}, Price: {self.price}, Quantity: {self.quantity}')

    def buy(self, quantity):
        """Handles reducing quantity and returns total price"""
        if quantity <= 0:
            raise ValueError("Product quantity must be positive")
        if quantity > self.quantity:
            raise ValueError("Product quantity must be less than or equal to quantity")
        self.set_quantity(self.quantity - quantity)
        return self.price * quantity
