class items:
    def __init__(self):
        self.name = ""
        self.age = 0

def namesearch(name_input):
    i = 0
    while i < 5:
        temp_name = data[i].name
        if name_input == temp_name:
            return data[i].age
        else:
            i = i + 1
    return -1

def avg_age():
    sum = 0
    x = 0
    while x < 5 and data[x].age != 0 :
        sum = sum + data[x].age
        x = x + 1
    average = sum / (x)
    return average

def new_person():
    data[4].name = input("Enter a new name: ")
    data[4].age = int(input("Enter the age: "))


# MAIN MODULE
data = [items() for i in range(5)]
data[0].name = "ali"
data[0].age = 13
data[1].name = "basit"
data[1].age = 15
data[2].name = "danish"
data[2].age = 14
data[3].name = "haroon"
data[3].age = 13

#search a name
name_input = input("Enter a name to search: ").lower()
age =  namesearch(name_input)
print(age)

#add new persom
new_person()
for x in range(5):
    print("Name: ",data[x].name, " Age: ", data[x].age)

#average age
print("The average age is: ", avg_age())
