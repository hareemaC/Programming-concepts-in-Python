class student:
    def __init__(self):
        self.rollno = 0 # Integer
        self.name = "" # String
        self.gpa = 0.0

def printall(size):
    global StudentList
    if size == 0:
        print("List is empty")
    else:
        print("rollno     name      GPA")
        for i in range(0, size):
            print(StudentList[i].rollno,"     ", StudentList[i].name,"     ", StudentList[i].gpa)

def search(rollno,size):
    x = 0
    while x < size and StudentList[x].rollno <= rollno:
        if StudentList[x].rollno == rollno:
            return x
        else:
            x = x + 1
    return -1

def add():
    global StudentList,size
    newrollno = int(input("Enter the roll number: "))
    newname = input("Enter the name: ")
    newgpa = float(input("Enter the gpa: "))
    if size == 10:
        print("Array is full")
    else:
        x = size - 1
        while x >= 0 and StudentList[x].rollno > newrollno :
            StudentList[x + 1] = StudentList[x]
            #StudentList[x + 1].rollno = StudentList[x].rollno
            #StudentList[x + 1].name = StudentList[x].name
            #StudentList[x + 1].gpa = StudentList[x].gpa
            x = x - 1
        StudentList[x + 1].rollno = newrollno
        StudentList[x + 1].name = newname
        StudentList[x + 1].gpa = newgpa
        size = size + 1

def delete(size):
    del_rollno = int(input("Enter a roll number to delete: "))
    x = 0
    while x < size and StudentList[x].rollno <= del_rollno:
        if StudentList[x].rollno == del_rollno:
            for y in range(x, size):
                StudentList[y].rollno = StudentList[y + 1].rollno
                StudentList[y].name = StudentList[y + 1].name
                StudentList[y].gpa = StudentList[y + 1].gpa
        else: 
            x = x + 1


# ******MAIN MODULE******
StudentList = [student() for i in range(10)]
size = 0
choice = ""
while choice != "0":
    print()
    print("1 to add a student")
    print("2 to print all students")
    print("3 to search a student by rollno")
    print("4 to delete")
    print("5 to edit a record")
    print("6 highest student")
    print("7 to print class average")
    print("0 to quit")
    choice = input("Enter your choice: ")
    print()
    if choice == '1':
        add()
    elif choice == '2':
        printall(size)
    elif choice == '3':
        rollno = int(input("Enter roll no: "))
        found = search(rollno,size)
        if found == -1:
            print("Student not found")
        else:
            print("Name :", StudentList[found].name)
            print("GPA :", StudentList[found].gpa)
    elif choice == '4':
        delete(size)
    elif choice == '5':
        pass
    elif choice == '6':
        pass
    elif choice == '7':
        pass
    elif choice == '0':
        print("goodbye")
    else:
        print("Invalid")
