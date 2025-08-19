cart = {}

def add_item():
    item = input("Enter item name? ")
    price = float(input("Enter item price? "))
    if item in cart:
        print("Item already present in cart")
    else:
        cart[item] = price
        print(f"{item} is added to cart.")

def view_cart():
    if not cart:
        print("There's nothing in cart.")
    else:
        print("---Shopping cart---")
        for item, price in cart.items():
            print(f"{item} - {price}")
        print("----------" * 2, end="")



def remove_item():
    if not cart:
        print("There's nothing in cart.")
    else:
        item = input("Enter item name? which u want to remove? ")
        if item in cart:
            del cart[item]
            print(f"{item} is removed from cart.")
        else:
            print(f"{item} not in cart.")

def checkout():
    if not cart:
        print("There's nothing in cart.")
    else:
        total = sum(cart.values())
        print("Final cart...")
        for item, price in cart.items():
            print(f"{item} - ₹{price}")
        print(f"Total bill is : {total}")
        print("\nThank you for shopping!\n")
        print("--------" * 2, end = "")

def menu():
    while True:
        print('1] Add an item to cart.')
        print('2] View the cart.')
        print('3] Remove an item from cart.')
        print('4] Checkout and exit.')

        choice = int(input('Enter your choice: '))
        match choice:
            case 1:
                add_item()
            case 2:
                view_cart()
            case 3:
                remove_item()
            case 4:
                checkout()
                break
            case _:
                print('Invalid choice! Try again.')

menu()