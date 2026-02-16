class Employee:
    def __init__(self,employee_name,employee_department,employee_salary,programming_language):
        self.employee_name=employee_name
        self.employee_department=employee_department
        self.employee_salary=employee_salary
        self.programming_language=programming_language

    def report_info(self):
        return f"Name: {self.employee_name} ,Department:{self.employee_department} ,Salary:{self.employee_salary} "
#child classes
class Manager(Employee):
    def manage(self):
        return f"My name is {self.employee_name} and i work in the {self.employee_department} department , my monthly salary is {self.employee_salary}"
class Developer(Employee):
    def developer(self):
        return f"My name is {self.employee_name} and i created {self.programming_language} language"
#create object
T1=Employee("Edward","I.C.T", 320000,"none")
print(T1.report_info())
T2=Manager("Bravin","accounting",60000,None)
print(T2.manage())
T3=Developer("Timothy_loch","Programmer",200000,"HTML")
print(T3.developer())


