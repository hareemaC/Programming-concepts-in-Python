class student:
    def __init__(self):
        self.rollno = 0 # Integer
        self.name = "" # String
        self.marks = [0.0 for x in range(5)]

def printall(size):
    global StudentList
    if size == 0:
        print("List is empty")
    else:
        print("rollno         name          mark1          marks2        mark3        marks4        marks5        total")
        for i in range(0, size):
            total = 0
            for y in range(5):
                total = total + StudentList[i].marks[y]
            print(StudentList[i].rollno,"       ", StudentList[i].name,"        ", StudentList[i].marks[0], "        ", StudentList[i].marks[1],"         ", StudentList[i].marks[2],"        ", StudentList[i].marks[3],"        ", StudentList[i].marks[4],"         ", total)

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
    if size == 10:
        print("Array is full")
    else:
        newrollno = int(input("Enter the roll number: "))
        newname = input("Enter the name: ")
        x = size - 1
        while x >= 0 and StudentList[x].rollno > newrollno:
            StudentList[x + 1].rollno = StudentList[x].rollno
            StudentList[x + 1].name = StudentList[x].name
            StudentList[x + 1].marks[0] = StudentList[x].marks[0]
            StudentList[x + 1].marks[1] = StudentList[x].marks[1]
            StudentList[x + 1].marks[2] = StudentList[x].marks[2]
            StudentList[x + 1].marks[3] = StudentList[x].marks[3]
            StudentList[x + 1].marks[4] = StudentList[x].marks[4]
            x = x - 1
        StudentList[x + 1].rollno = newrollno
        StudentList[x + 1].name = newname
        StudentList[x + 1].marks[0] = float(input("Enter the marks: "))
        StudentList[x + 1].marks[1] = float(input("Enter the marks: "))
        StudentList[x + 1].marks[2] = float(input("Enter the marks: "))
        StudentList[x + 1].marks[3] = float(input("Enter the marks: "))
        StudentList[x + 1].marks[4] = float(input("Enter the marks: "))
        size = size + 1

def edit():
    global size, StudentList
    newrollno = int(input("Enter a roll number to modify: "))
    x = 0
    while x < size and StudentList[x].rollno <= newrollno:
        if StudentList[x].rollno == newrollno:
            for i in range(5):
                new_marks = float(input("Enter new marks: "))
                StudentList[x].marks[i] = new_marks
            x = x + 1
        else:
            x = x + 1

def delete():
    global size, StudentList
    del_rollno = int(input("Enter a roll number to delete: "))
    found = search(del_rollno,size)
    if found == -1:
        print("Roll number not in list")
    else: 
        for y in range(found, size):
            StudentList[y]= StudentList[y + 1]
        size = size - 1

def avg_student():
    rollnum = int(input("Enter the roll number: "))
    x = 0
    while x < size and StudentList[x].rollno <= rollnum:
        if StudentList[x].rollno == rollnum:
            sum = 0
            for i in range(5):
                sum = sum + StudentList[x].marks[i]
            print("The average marks are :", sum / 5)
            x = x + 1
        else:
            x = x + 1

def class_avg():
    global size, StudentList
    sum = 0
    for x in range(size):
        for i in range(5):
            sum = sum + StudentList[x].marks[i]
    print("The class average is ", sum / size)

def highest_marks():
    global size, StudentList
    highest = 0
    for x in range(size):
        sum = 0
        for i in range(5):
            sum = sum + StudentList[x].marks[i]
        if sum > highest:
            index = x
            highest = sum
    return StudentList[index]

def get_least(student):
    least = student.marks[0]
    for x in range(1,5):
        if student.marks[x] < least:
            least = student.marks[x]
    return least

def avg_least():
    global size, StudentList 
    sum = 0
    for i in range(size):
        least = get_least(StudentList[i])
        sum = sum + least
    avg = sum / size
    return avg

def save_to_file():
    global size, StudentList
    fp = open("task91.txt", "w")
    for x in range(size):
        fp.write(str(StudentList[x].rollno) + "\n")
        fp.write(StudentList[x].name + "\n")
        for marks in range(5):
            fp.write(str(StudentList[x].marks[marks]) + ",")
        fp.write("\n")
    fp.close()

def load_data():
    global size, StudentList
    fp = open("task91.txt", "r")
    line = fp.readline().strip()
    while line != "" and size < 10:
        StudentList[size].rollno = int(line)
        line = fp.readline().strip()
        StudentList[size].name = line
        line = fp.readline().strip()
        marks = ""
        char = ''
        x = 0
        for i in range(len(line)):
            char = line[i]
            if char == ',':
                StudentList[size].marks[x] = int(marks)
                x = x + 1
                marks = ""
            else:
                marks = marks + char
        StudentList[size].marks[x] = int(marks)
        #marks_line = line.split(",")
        #StudentList[size].marks = [int(mark) for mark in marks_line]
        size = size + 1
        line = fp.readline().strip()
    fp.close()

# ******MAIN MODULE******
StudentList = [student() for i in range(10)]
size = 0
choice = ""
while choice != "0":
    print()
    print("1 to add a student") #done
    print("2 to print all students") #done
    print("3 to search a student by rollno") #done
    print("4 to edit") #done
    print("5 to delete") #done
    print("6 to print average marks of a student") #done
    print("7 to Print the Class Average Marks of Total") #dine
    print("8 to Print the Name and Marks Of Class highest Total. ") #done
    print("9 to print Average of Least Mark") #done
    print("A to Save to File ")
    print("B to Load From File") #done
    print("0 to quit") #done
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
            for i in range(5):
                print("Marks ", i + 1, ":", StudentList[found].marks[i])
    elif choice == '4':
        edit()
    elif choice == '5':
        delete()
    elif choice == '6':
        avg_student()
    elif choice == '7':
        class_avg()
    elif choice == '8':
        std_record = highest_marks()
        print("Student with highest total marks: ", std_record.name)
        sum = 0
        for i in range(5):
            sum = sum + std_record.marks[i]
        print("The highest total marks are: ", sum)
    elif choice == '9':
        average = avg_least()
        print("Average of least marks is", average)
    elif choice == 'A':
        save_to_file()
    elif choice == 'B':
        load_data()
    elif choice == '0':
        print("goodbye")
    else:
        print("Invalid")
