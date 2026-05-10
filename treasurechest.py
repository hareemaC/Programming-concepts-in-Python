class Treasurechest:
    def __init__(self,Q,A,P):
        self.__question = Q 
        self.__answer = A 
        self.__points = P 
    
    def get_question(self):
        return self.__question
    
    def check_answer(self,answer):
        if answer == self.__answer:
            return True
        else:
            return False
    
    def getPoints(self,attempts):
        if attempts == 1:
            return int(self.__points)
        elif attempts == 2:
            return int(int(self.__points)/2)
        elif attempts == 3 or attempts == 4:
            return int(int(self.__points)/3)
        else:
            return 0

try:
    def readData():
        global arraytreasure
        fp = open("TreasureChestData.txt", "r")
        line = fp.readline().strip()
        while line != "":
            question = line
            line = fp.readline().strip()
            answer = line
            line = fp.readline().strip()
            points = line
            Treasure = Treasurechest(question,answer,points)
            arraytreasure.append(Treasure)
            line = fp.readline().strip()
        fp.close()
except:
    print("File not found.")

#********MAIN MODULE*********
arraytreasure = [] #array of treasure
readData()
usernum = int(input("Enter a question between 1 to 5: "))
real_ans = False
attempts = 0
while real_ans != True:
    print(arraytreasure[usernum - 1].get_question())
    user_answer = input("Enter your answer: ")
    real_ans = arraytreasure[usernum - 1].check_answer(user_answer)
    attempts = attempts + 1
points = arraytreasure[usernum - 1].getPoints(attempts)
print("Your points are: ", points)
