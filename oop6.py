class Student:
    def __init__(self):
        self.__name = ""
        self.__marks = [] 

    def set_name(self,name):
        self.__name = name

    def set_marks(self,markslist):
        for x in range(5):
            temp = markslist[x]
            self.__marks.append(temp)
    
    def calc_total(self):
        sum = 0
        for x in range(5):
            sum = sum + self.__marks[x]
        return sum
    
    def calc_avg(self):
        sum = self.calc_total()
        avg = sum / 5
        return avg
    
    def display(self):
        print(self.__name)
        for i in range(5):
            print(self.__marks[i])
        total = self.calc_total()
        print("The total marks are ", total)
        avg = self.calc_avg()
        print("The average is ",avg)

s1 = Student()
s2 = Student()
s1.set_name("Hina Tariq")
s1.set_marks([78,85,90,67,88])
s1.display()
s2.set_name("Adeel Farooq")
s2.set_marks([65,86,96,75,83])
s2.display()