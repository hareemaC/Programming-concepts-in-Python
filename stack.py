def push(NewItem):
    global top, MyStack
    if top == 4:
        print("Stack is full")
    else:
        top = top + 1
        MyStack[top] = NewItem

def pop():
    global top, MyStack
    if top == -1:
        print("Stack is empty")
    else:
        temp = MyStack[top]
        top = top - 1
        print(temp, "has been popped.")


def PrintAll():
    global MyStack, top
    if top == -1:
        print("Stack is empty")
    else:
        i = top
        while i > -1:
            print(MyStack[i])
            i = i - 1

# *****MAIN MODULE*****
#declare MyStack : array[0:9] of string
#declare top = integer
MyStack = [''] * 5
top = -1

push("bb")
push("ff")
push("ss")
push("qq")
PrintAll()
pop()
pop()
push("dd")
push("zz")
push("hh")
push("mm")
PrintAll()