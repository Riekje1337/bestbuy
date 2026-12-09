class Product:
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
        return self.quantity

    def set_quantity(self, quantity):
        self.quantity = quantity
        if quantity == 0:
            self.deactivate()

    def is_active(self):
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        print(f'{self.name}, Price: {self.price}, Quantity: {self.quantity}')

    def buy(self, quantity):
        if quantity <= 0:
            raise ValueError("Product quantity must be positive")
        if quantity > self.quantity:
            raise ValueError("Product quantity must be less than or equal to quantity")
        self.set_quantity(self.quantity - quantity)
        return self.price * quantity
