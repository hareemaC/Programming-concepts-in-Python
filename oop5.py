class Item:
    def __init__(self):
        self.__itemid = 0
        self.__name = ""
        self.__price = 0.0
    
    def set_id(self,id):
        self.__itemid = id
    
    def set_name(self,name):
        self.__name = name
    
    def set_price(self,price):
        self.__price = price
    
    def get_id(self):
        return self.__itemid
    
    def get_name(self):
        return self.__name
    
    def get_price(self):
        return self.__price
    
    def adjust_price(self,price):
        self.__price = self.__price + price
    
#   MAIN MODULE
Itemlist = [Item() for x in range(3)]
for i in range(3):
    Itemlist[i].set_id(int(input("Enter the item id: ")))
    Itemlist[i].set_name(input("Enter the item name: "))
    Itemlist[i].set_price(float(input("Enter the item price: ")))

for i in range(3):
    print(Itemlist[i].get_id())
    print(Itemlist[i].get_name())
    print(Itemlist[i].get_price())

print()
Itemlist[2].adjust_price(-500)
print(Itemlist[2].get_price())

print()
print(Itemlist[1].get_id())
print(Itemlist[1].get_name())
print(Itemlist[1].get_price())
