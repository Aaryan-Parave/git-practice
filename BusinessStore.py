class StoreProduct:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def display(self):
        print("Product ID:", self.product_id)
        print("Name:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print()

class BusinessStore:
    def __init__(self):
        self.products = {101: StoreProduct(101, "Laptop", 45000, 10), 102: StoreProduct(102, "Mobile", 15000, 20), 103: StoreProduct(103, "Tablet", 25000, 15)}

    def display_products(self):

        print("---Available Products:---")
        for product in self.products.values():
            product.display()

    def buy_product(self, product_id, quantity):
        if product_id in self.products:
            product = self.products[product_id]
            if product.quantity >= quantity:
                product.quantity -= quantity
                bill = product.price * quantity
                print(f"Successfully purchased {quantity} units of {product.name}.")
                print(f"Total bill: {bill}")    
            else:
                print("Insufficient quantity available.")
        else:
            print("Product not found.")

    def sell_product(self, product_id, quantity):
        if product_id in self.products:
            product = self.products[product_id]
            product.quantity += quantity
            print(f"successfully added {quantity} units of {product.name}")

        else:
            print(product_id, "product not found.")

    def add_product(self, product_id, name, price, quantity):
        if product_id in self.products:
            print("product already exists. Use sell products")
        else:
            product = StoreProduct(product_id, name, price, quantity)
            self.products[product_id] = product
            print("Product added successfully!")



def main():
    business = BusinessStore()

    while True:
        print("0. Exit")
        print("1. Display Products")
        print("2. Buy Product")
        print("3. Sell Product")
        print("4. Add Product")
        choice = input("Enter your choice: ")

        if choice == "1":
            business.display_products()
        elif choice == "2":
            product_id = int(input("Enter product ID: "))
            quantity = int(input("Enter quantity: "))
            business.buy_product(product_id, quantity)
        elif choice == "3":
            product_id = int(input("Enter product ID: "))
            quantity = int(input("Enter quantity: "))
            business.sell_product(product_id, quantity)
        elif choice == "4":
            product_id = int(input("Enter peoduct ID:"))
            name = str(input("Name:"))
            price = int(input("Price:"))
            quantity = int(input("Quantity:"))

            business.add_product(product_id, name, price, quantity)
        elif choice == "0":
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
# b1 = BusinessStore()
# b1.display_products()
# b1.buy_product(101, 2)