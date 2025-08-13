from models.product import Product
from models.cart import Cart
from models.store import Store

#Product Data Storage

store = Store()

store.add_product(Product(1, "Jersy", 480, "Stay Warm For Winter with this Mink texture Jersey"))
store.add_product(Product(2, "Denim Jeans", 699, "100% Denim - Durable quality"))
store.add_product(Product(3, "T-Shirt", 299, "100% Cotton - High quality and Durability you can trust!"))


#instantiate a cart object
cart = Cart()


def list_products():
    print("\nAvailable Products:")
    for p in store.list_products:
        print(p)


def show_cart():
    print("\Cart")
    if not cart.items:
        print("Your Cart is Empty")
    else:
        for item in cart.items:
            print(f"{item.product.id}.{item.product.name} x {item.quantity} = R{item.product.price * item.quantity}")
        print(f"Total:  R{cart.total()}")


def main_menu():

    

    while True:
        print("\n--- Welcome To Sellify ---")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Remove From Cart")
        print("5. Checkout")
        print("0. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
           
           while True:
            list_products()
            opt = input("\n0. Back\n Enter Your Choice: ")

            if opt == "0":
                #go back to main menu
                break
            else:
                print("Invalid Input, Enter From The Options Provided")
            

        
        elif choice == "2":
            #Add to Cart
            try:
                product_id = int(input("Enter Product ID to Add: "))
                quantity = int(input("Enter quantity: "))
                

                #look for product id
                product = store.get_product_by_id(product_id)

                if product:
                    cart.add_product(product, quantity)
                    print(f"{product.name} ✅Added to Cart")
                else:
                    print("❌ Product Not Found")

            except ValueError:
                print("⚠ Invalid Input. Please enter a number")

        elif choice == "3":
            #Show Cart
            show_cart()

        elif choice == "4":
            #remove a product from cart
            try:
                product_id = int(input("Enter Product ID to Remove: "))
                cart.remove_product(product_id)
                print("Removed From Cart")
            except ValueError:
                print("⚠Invalid Input")
        elif choice == "5":
            #Show Cart and Simulate Checkout
            show_cart()
            print("Thank You for shopping at Shellify!")
            break

        elif choice == "0":
            #Exit the App
            print("Exiting Sellify... \n Goodbye!")
            break

        else:
            print("❌ Invalid Option. Please Choose a Number From the List Provided")

#ensure that only the main menu runs when you execute the file
if __name__ == "__main__":
    main_menu()