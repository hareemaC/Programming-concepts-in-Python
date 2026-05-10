class student :
    def __init__(self):
        self.__rollno = 0
        self.__name = ""
    
    def set_rollno(self,r):
        self.__rollno = r

    def set_name(self,n):
        self.__name = n
    
    def get_rollno(self):
        return self.__rollno
    
    def get_name(self):
        return self.__name

s = student()

s.set_rollno(5)
s.set_name("ali")
print(s.get_rollno())
print(s.get_name())
