def add(name):
    global freepointer, headpointer, datalist,pointerlist
    if freepointer == -1:
        print("No node available")
    else:
        newpointer = freepointer
        datalist[freepointer] = name
        freepointer = pointerlist[freepointer]
        cp = headpointer
        while datalist[cp] < name and cp != -1:
            pp = cp
            cp = pointerlist[cp]
        if cp == headpointer:
            headpointer = newpointer
            pointerlist[newpointer] = cp 
        else:    
            pointerlist[pp] = newpointer
            pointerlist[newpointer] = cp

def search(name):
    global headpointer,datalist,pointerlist
    cp = headpointer
    while datalist[cp] <= name and cp != -1:
        if name == datalist[cp]:
            return True
        else:
            cp = pointerlist[cp]
    return False

def printall():
    global headpointer,pointerlist, datalist
    if headpointer == -1:
        print("linked list is empty")
    else:
        cp = headpointer
        while cp != -1:
            print(datalist[cp])
            cp = pointerlist[cp]

def delete(name):
    global headpointer,freepointer,datalist,pointerlist
    found = search(name)
    if found == True:
        if headpointer == -1:
            print("Link list is empty.")
        else:
            cp = headpointer
            while datalist[cp] != name and cp != -1:
                pp = cp
                cp = pointerlist[cp]
            if cp == headpointer:
                headpointer = pointerlist[cp]
            else:    
                pointerlist[pp] = pointerlist[cp]
            pointerlist[cp] = freepointer
            freepointer = cp
    else:
        print("name not in list")

def print_some():
    if headpointer == -1:
        print("linked list is empty")
    else:
        name = input("Enter a name: ")
        cp = headpointer
        while datalist[cp] < name and cp != -1:
            cp = pointerlist[cp]
        while cp != -1:
            print(datalist[cp])
            cp = pointerlist[cp]

#main module
freepointer = 3
headpointer = 4
datalist = ["" for x in range(7)]
pointerlist = [0 for x in range(7)]
pointerlist[0] = 1
pointerlist[1] = -1
pointerlist[2] = 6
pointerlist[3] = 5
pointerlist[4] = 2
pointerlist[5] = 0
pointerlist[6] = -1
datalist[2] = "danish"
datalist[4] = "basit"
datalist[6] = "faraz"

choice = ""
while choice != "6":
    print()
    print("1 to add a node")
    print("2 to search a node")
    print("3 to print all")
    print("4 to delete a node")
    print("5 to print some")
    print("6 to quit")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter the data to add: ")
        add(name)
    elif choice == "2":
        name = input("Enter the data to search: ")
        found = search(name)
        if found == True:
            print("Name Found")
        else:
            print("Name Not Found")
    elif choice == "3":
        printall()
    elif choice == "4":
        name = input("Enter the name to delete: ")
        delete(name)
    elif choice == "5":
        print_some()
    elif choice == "6":
        print("END")
    else:
        print(("ERROR AT INPUT, TRY AGAIN"))