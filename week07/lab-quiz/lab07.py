class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, quantity):
        if quantity > 0 and quantity <= self.stock:
            self.stock -= quantity
            print("Sale Successful!")
        else:
            print("Sale Not Successful!")

    def restock(self, adding):
        if adding > 0:
            self.stock += adding
            print("Restock Successful!")
            print(f"Current Stock Quantity: {self.stock}")
        else:
            print("Restock Not Successful!")


inventory = {
    "ID01": Product("chess set", 95.90, 24),
    "ID02": Product("chess clock", 14.90, 57)
}

while True:
    cmd = input("Please enter the command (exit/show/sell/restock/report): ").strip().lower()

    if cmd == "exit":
        print("Finished the Program")
        break

    elif cmd == "show":
        for code, values in inventory.items():
            print(f"ID: {code} \n Product Name: {values.name} \n Product Price: {values.price} \n Product Stocks: {values.stock}")

    elif cmd == "sell":
        code = input("Please enter the product code: ").strip().upper()
        if code in inventory:
            sell_input = input("Please enter the sell quantity: ").strip()
            if sell_input.isdigit():
                inventory[code].sell(int(sell_input))
            else:
                print("Invalid quantity!")
        else:
            print("Product Not Found")

    elif cmd == "restock":
        code = input("Please enter the product code: ").strip().upper()
        if code in inventory:
            restock_input = input("Please enter the restock quantity: ").strip()
            if restock_input.isdigit():
                inventory[code].restock(int(restock_input))
            else:
                print("Invalid quantity!")
        else:
            print("Product Not Found")

    elif cmd == "report":
        total_price = 0.0
        for values in inventory.values():
            total_price += values.price * values.stock
        print(f"Summary: {total_price:.2f}")

    else:
        print("Invalid Command!")