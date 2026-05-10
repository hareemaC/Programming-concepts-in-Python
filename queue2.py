def enqueue(newitem):
    global myqueue,tail,size
    if size == 5:
        print("Queue is full.")
    else:
        tail = tail + 1
        if tail > 4:
            tail = 0
        myqueue[tail] = newitem
        size = size + 1
 
def dequeue():
    global head, size, myqueue
    if size == 0:
        return -1
    else:
        temp = myqueue[head]
        head = head + 1
        if head > 4:
            head = 0
        size = size - 1
        return temp

def printall():
    global size, head, tail, myqueue
    if size == 0:
        print("Queue is empty.")
    else:
        if head <= tail:
            for x in range(head, tail + 1):
                print(myqueue[x])
        else:
            for x in range(head, 5):
                print(myqueue[x])
            for i in range(0, tail + 1):
                print(myqueue[i])
    
def search(searchitem):
    global myqueue, size
    found = False
    i = head
    x = 0
    while found == False and x <= size:
        if searchitem == myqueue[i]:
            return True
        else:
            i = i + 1
            if i > 4:
                i = 0
            x = x + 1
    return False

#MAIN MODULE
myqueue = [0] * 5
head = 0
tail = -1
size = 0

enqueue(55)
enqueue(22)
enqueue(99)
enqueue(44)
printall()
input()
enqueue(33)
enqueue(77)
input()
temp = dequeue()
print(temp, "has been removed")
input()
temp = dequeue()
print(temp, "has been removed")
input()
temp = dequeue()
print(temp, "has been removed")
input()
enqueue(77)
enqueue(11)
printall()

searchitem = int(input("Enter an item to search: "))
temp = search(searchitem)
if temp == True:
    print("Item found.")
else:
    print("Item not found.")