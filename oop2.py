class Book:
    def __init__(self):
        self.__title = ""
        self.__author= ""
        self.__isbn = ""
    
    def set_title(self,title):
        self.__title = title
    
    def set_author(self,author):
        self.__author = author

    def set_isbn(self,isbn):
        self.__isbn = isbn
    
    def display_details(self):
        print(self.__title)
        print(self.__author)
        print(self.__isbn)
    
    def isAuthor(self,authorname):
        if self.__author == authorname:
            return True
        else:
            return False

book1 = Book()
book2 = Book()
book1.set_title("The Alchemist")
book1.set_author("Paulo Coelho")
book1.set_isbn("1234567890")
book2.set_title("1984")
book2.set_author("George Orwell")
book2.set_isbn("0987654321")
book1.display_details()
book2.display_details()
print(book1.isAuthor("Paulo Coelho"))
print(book2.isAuthor("JK Rowling"))
