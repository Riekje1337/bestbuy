from products import Product
from store import Store

def print_all_products(products):
    """Prints all products in order"""
    print('------')
    for idx, product in enumerate(products):
        print(
            f'{idx + 1}. {product.name}, Price: ${product.price}, Quantity: {product.quantity}'
        )
    print('------')

def make_order(products):
    """Handles user input for order"""
    shopping_list = []
    print('When you want to finish order, enter empty text.')
    while True:
        product_number = input('Which product # do you want? ')
        if product_number == '':
            break

        product_amount = input("What amount do you want? ")
        if product_amount == '':
            break

        if (not product_number.isdigit() or
                int(product_number) >= len(products) or
                not product_amount.isdigit()):
            print('Error adding product')
            continue
        shopping_list.append((
            products[int(product_number) - 1],
            int(product_amount),
        ))
        print('Product added to list!')
        continue
    return shopping_list

def start(best_buy):
    """Handles program flow"""
    while True:
        action = input('''Store Menu
-------
1. List all products in store
2. Show total amount in store
3. Make an order
4. Quit
Please choose a number: ''')
        if action not in "1234" or len(action) != 1:
            print("Error with you choice! Try again!")
            continue
        if action == '1':
            products = best_buy.get_all_products()
            print_all_products(products)
            continue
        if action == '2':
            print(f'Total of {best_buy.get_total_quantity()} items in store')
            continue
        if action == '3':
            products = best_buy.get_all_products()
            print_all_products(products)
            shopping_cart = make_order(products)
            if shopping_cart and len(shopping_cart) > 0:
                try:
                    price = Store.order(best_buy, shopping_cart)
                    print('*******')
                    print(f'Order made! Total payment: ${price}')
                except ValueError as error:
                    print(f'Error while making order! {error}')
            continue
        if action == '4':
            break

def main():
    product_list = [
        Product("MacBook Air M2", price=1450, quantity=100),
        Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        Product("Google Pixel 7", price=500, quantity=250)
    ]
    best_buy = Store(product_list)

    start(best_buy)

if __name__ == '__main__':
    main()
