##2. Create a class Student with attributes name and marks. Create three objects
##of the class and display their details using a method show_details().

class student:
    def __init__(self,name,marks):
        self.name=name
        self.mark=marks

    def show_details(self):
        print(f"Student name:{self.name}")
        print(f"Marks Obtained:{self.mark}")

ob1=student("joe",(56,78,89,90,67))
ob2=student("jonas",(87,98,65,85,49))
ob3=student("charles",(91,95,89,71,69))

ob1.show_details()
ob2.show_details()
ob3.show_details()
