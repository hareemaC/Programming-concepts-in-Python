class Picture:
    def __init__(self,description,width,height,framecolor):
        #Private Description,framecolor As string
        #Private Height,Width As Integer
        self.__Description = description
        self.__Width = width
        self.__Height = height
        self.__framecolor = framecolor

    def get_description(self):
        return self.__Description
    
    def get_height(self):
        return self.__Height
    
    def get_width(self):
        return self.__Width
    
    def get_color(self):
        return self.__framecolor
        
    def set_description(self,description):
        self.__Description = description
    
def Read_data():
    global array_picture
    try: 
        fp = open("pictures.txt", "r")
        line = fp.readline().strip()
        i = 0
        while line != "":
            description = line
            width = fp.readline().strip()
            height = fp.readline().strip()
            framecolor = fp.readline().strip()
            temp = Picture(description,width,height,framecolor)
            array_picture[i] = temp
            i = i + 1
            line = fp.readline().strip()
        fp.close()
        return i
    except:
        print("File not found.")

# ******MAIN MODULE*******
array_picture = [Picture for i in range(100)] #Array[0:99] of Picture
x = Read_data()
print("Number of pictures in array is ", x)
user_color = input("Enter the color of picture: ").lower()
user_width = int(input("Enter the max width of picture: "))
user_height = int(input("Enter the max height of picture: "))
found = False
i = 0
while found == False and i <x:
    if array_picture[i].get_color() == user_color and int(array_picture[i].get_height()) <= user_height and int(array_picture[i].get_width()) <= user_width:
        print(array_picture[i].get_description())
        found = True
    else:
        i = i + 1
