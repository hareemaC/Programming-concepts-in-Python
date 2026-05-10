class node:
    def __init__(self):
        self.data = ""
        self.pointer = 0

def printall():
    global linkedlist,headpointer
    if headpointer == -1:
        print("Link list is empty")
    else:
        currentpointer = headpointer
        while currentpointer != -1:
            print(linkedlist[currentpointer].data)
            currentpointer = linkedlist[currentpointer].pointer

def search(searchitem):
    global linkedlist,headpointer
    if headpointer == -1:
        return False
    else:
        currentpointer = headpointer
        found = False
        while currentpointer != -1 and found != True:
            if searchitem == linkedlist[currentpointer].data:
                return True
            else:
                currentpointer = linkedlist[currentpointer].pointer
        return False

def add():
    global linkedlist,headpointer, freepointer
    if freepointer == -1:
        print("list is empty")
    else:
        item = input("Enter new item: ")
        #updaaate free list
        newptr = freepointer
        linkedlist[freepointer].data = item
        freepointer = linkedlist[freepointer].pointer
        #find the correct spot
        currentptr = headpointer
        while linkedlist[currentptr].data < item and currentptr != -1:
            prevptr = currentptr
            currentptr = linkedlist[currentptr].pointer
        #adjust the pointers
        if currentptr == headpointer:
            linkedlist[newptr].pointer = headpointer
            headpointer = newptr
        else:
            linkedlist[prevptr].pointer = newptr
            linkedlist[newptr].pointer = currentptr

def delete(deleteitem):
    global headpointer, freepointer, linkedlist
    cp = headpointer
    while linkedlist[cp].data != deleteitem:
        pp = cp
        cp = linkedlist[cp].pointer
    if cp == headpointer:
        headpointer = linkedlist[cp].pointer
    else:
        linkedlist[pp].pointer = linkedlist[cp].pointer
    linkedlist[cp].pointer = freepointer
    freepointer = cp

def print_some(item):
    global headpointer,linkedlist
    cp = headpointer
    while linkedlist[cp].data < item and cp != -1:
        cp = linkedlist[cp].pointer
    while cp != -1:
        cp = linkedlist[cp].pointer
        print(linkedlist[cp].data)

def reverse(headpointer):
    global linkedlist
    temp = ["" for i in range(7)]
    cp = headpointer
    x = 0
    while cp != -1:
        temp[x] = linkedlist[cp].data
        cp = linkedlist[cp].pointer
        x = x + 1
    cp = headpointer
    y = x - 1
    while y > -1:
        linkedlist[cp].data = temp[y]
        cp = linkedlist[cp].pointer
        y = y - 1

#********MAIN MODULE********
linkedlist = [node() for i in range(7)]
freepointer = 4
linkedlist[4].pointer = 1
linkedlist[1].pointer = 6
linkedlist[6].pointer = 0
linkedlist[0].pointer = 5
linkedlist[5].pointer = 2
linkedlist[2].pointer = 3
linkedlist[3].pointer = -1
headpointer = -1
choice = ""
while choice != "7":
    print()
    print("1 to add a node")
    print("2 to search a node")
    print("3 to print all")
    print("4 to delete a node")
    print("5 to print some")
    print("6 to reverse")
    print("7 to quit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add()
    elif choice == "2":
        searchitem = input("Enter data to search: ")
        found = search(searchitem)
        if found == True:
            print("Item found")
        else:
            print("Item not found")
    elif choice == "3":
        printall()
    elif choice == "4":
        if headpointer == -1:
            print("Link list is empty")
        else:
            deleteitem = input("Enter the data to delete: ")
            if search(deleteitem) ==False:
                print("Data not found")
            else:
                delete(deleteitem)
    elif choice == "5":
        item = input("Enter the data: ")
        print_some(item)
    elif choice == "6":
        reverse(headpointer)
    elif choice == "7":
        print("end.")
    else:
        print("invalid input")
