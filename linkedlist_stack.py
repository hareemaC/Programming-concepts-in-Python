class node:
    def __init__(self):
        self.data = ""
        self.pointer = 0

def push(item):
    global tos, freepointer,linkedlist
    if freepointer == -1:
        print("No free nodes available")
    else:
        linkedlist[freepointer].data = item
        newpointer = freepointer
        freepointer = linkedlist[freepointer].pointer
        if tos == -1:
            tos = newpointer
            linkedlist[newpointer].pointer = -1
        else:
            linkedlist[newpointer].pointer = tos
            tos = newpointer

def pop():
    global tos, freepointer,linkedlist
    if tos == -1:
        print("link list is empty")
    else:
        newpointer = tos
        tos = linkedlist[tos].pointer
        linkedlist[newpointer].pointer = freepointer
        freepointer = newpointer


def print_all():
    if tos == -1:
        print("Linked list is empty")
    else:
        cp = tos
        while cp != -1:
            print(linkedlist[cp].data)
            cp = linkedlist[cp].pointer

def search(item):
    global tos,linkedlist
    if tos == -1:
        print("link list is empty")
    else:
        cp = tos
        while cp != -1:
            if linkedlist[cp].data == item:
                return True
            else:
                cp = linkedlist[cp].pointer
        return False

# ******MAIN MODULE********
freepointer = 4
linkedlist = [node() for i in range(7)]
linkedlist[4].pointer = 1
linkedlist[1].pointer = 6
linkedlist[6].pointer = 0
linkedlist[0].pointer = 5
linkedlist[5].pointer = 2
linkedlist[2].pointer = 3
linkedlist[3].pointer = -1
tos = -1
choice = ""
while choice != "5":
    print("1 to PUSH")
    print("2 to POP")
    print("3 to print all")
    print("4 to search")
    print("5 to quit")
    choice = input("Enter your choice: ")
    if choice == "1":
        item = input("Enter the data to add: ")
        push(item)
    elif choice == "2":
        pop()
    elif choice == "3":
        print_all()
    elif choice == "4":
        found = search(input("Enter the data to search: "))
        if found == True:
            print("FOUND")
        else:
            print("NOT FOUND")
    elif choice == "5":
        print("END")
    else:
        print("ERROR AT INPUT, TRY AGAIN")