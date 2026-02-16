#create a class called student with the first letter capital
class Student:
    #contructor
    def __init__(self,name,course):
        self.name=name
        self.course=course

    #method
    def introduce(self):
        return (f"My name is {self.name} and i"
                f"study {self.course}")

#create object
student1=Student("Timothy","software engineering")
print(student1.introduce())
student2=Student("Erick","Mechatronic engineering")
print(student2.introduce())