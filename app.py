import time
class Items:

    def __init__(self , name,price,quantity):
        self.items = []
        self.__name=name
        self.__price=price
        self.__quantity=quantity
        
    @property
    def get_name(self):
        return self.__name
    @property
    def get_price(self):
        return self.__price
        
    @property
    def get_quantity(self):
        return self.__quantity
        
    def has_stock(self)->bool:
        return self.__quantity > 0
        
    def dispense(self)-> bool:
        if self.has_stock():
            self.__quantity-=1
            return True
        else:
            print("Sorry {} has out of stock".format(self.__name))
            return False
    def __repr__(self):
        return "Item(name:{}, price:{}, quantity:{})".format(self.__name,self.__price,self.__quantity)
    
class VendingMachine:
    def __init__(self):
        self.__inventory= {}
        self.__current_balance=0.0

    @property
    def get_current_balance(self):
        return self.__current_balance
    
    def stock_items(self,slot:str,item:Items):
        self.__inventory[slot]=item
        print("Stocked {} in slot {}".format(item,slot))

    def display_items(self):
        print("Available items in vending machine:")
        for slot,item in self.__inventory.items():

            price_str="${:.2f}".format(item.get_price/100)

            if item.has_stock():
                stock_str= f"{item.get_quantity} available"
            else:
                print("Out of stock")
            print("Slot {}: {} - {} ({} available)".format(slot,item.get_name,price_str,item.get_quantity))
            print("_____________________________________")

    def insert_money(self,amount:float):
        if amount>0:
            self.__current_balance+=amount
            print("Inserted ${:.2f}. Current balance: ${:.2f}.".format(amount,self.__current_balance/100))
        else: 
            print("Invalid amount. Please insert a positive amount.")
    def return_change(self)-> float:
        if self.__current_balance>0:
            change=self.__current_balance
            print("Returning change: ${:.2f}".format(change/100))
            self.__current_balance=0
        else:
            print("No change to return.")
    def select_item(self,slot:str):
        if slot not in self.__inventory:
            print("Invalid slot selection.")
            return
        item=self.__inventory[slot]
        if not item.has_stock():
            print("Selected item {} is out of stock.".format(item.get_name))
            return
        if self.__current_balance<item.get_price:
            needed=item.get_price-self.__current_balance
            print("Insufficient balance. Please insert additional ${:.2f}.".format(needed/100))
            return
        if item.dispense():
            self.__current_balance-=item.get_price
            print("Dispensed {}. Remaining balance: ${:.2f}. thank you..!".format(item.get_name,self.__current_balance/100))
            self.return_change()
        else:
            print("Failed to dispense item.")
def main():
    item1=Items("Soda",125,5)
    item2=Items("Chips",100,5)
    item3=Items("Chocolate",50,10)
    item4=Items("Gum",75,0)
    vm=VendingMachine()

    vm.stock_items("A1",item1)
    vm.stock_items("A2",item2)  
    vm.stock_items("B1",item3)
    vm.stock_items("B2",item4)

    print("\n Vending Machine Initialized.\n")

    while True:
        print("\n================= Vending Machine ================ \n")
        vm.display_items()
        print("Current Balance: ${:.2f}".format(vm.get_current_balance/100))

        print("=============================================== \n")
        print("Options: ")
        print("1. Insert Money")    
        print("2. Select Item")
        print("3. Return Change")   
        print("4. Exit")

        choice=input("Please select an option (1-4): ")

        if choice=="1":
            amount=float(input("Enter amount to insert (in dollars): "))
            vm.insert_money(int(amount*100))
        elif choice=="2":
            slot=input("Enter the slot of the item you want to select (e.g., A1, B2): ")
            vm.select_item(slot.upper())    
        elif choice=="3":
            vm.return_change()
        elif choice=="4":
            print("Exiting Vending Machine. Goodbye!")
            break
        else:
            print("Invalid selection. Please try again.")
        time.sleep(2)   

if __name__=="__main__":
    main()