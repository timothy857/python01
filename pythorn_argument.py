def students(fname, lname, age):
    print(f"student name {fname} {lname}, Age is {age} ")
students("Timothy", "Loch", 22)
students("John", "Kamau" ,25 )
students("Albano", "joseph", 18)
students("Sandra", "Kerubo", 18)
students("Mercy","Loreen", 20)

def add_two_numbers(a,b):
    return a+b
result=add_two_numbers(4,23)
print(result)

def multiply_three_numbers(num1,num2,num3):
    return num1*num2,num2*num3,num1*num3
result=multiply_three_numbers(5,12,18)
print(result)