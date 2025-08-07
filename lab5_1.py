##1. Create a class Book with attributes title, author, and price. Write a
##constructor to initialize these values and create an object with sample data.
##● Add a method display_info() to the Book class that prints the book's
##title, author, and price. Call this method using a Book object.
##● Add a method update_price(new_price) to the Book class that updates
##the book's price. Demonstrate how to use it with an object.

class Book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price

    def display_info(self):
        print("----Book Information----\n")
        print(f"Book Title:{self.title}\nAuthor:{self.author}\nPrice:Rs.{self.price}")

    def update_price(self,new_price):
        self.price=new_price
        print("\nUPDATED RECORD\n")
        self.display_info()
        

ob1=Book("Harry Potter","Jk.Rowling",1500.00)
ob1.display_info()
new_price=float(input("Enter New price:Rs."))
ob1.update_price(new_price)


