import datetime

class Employee:
    #class variables
    number_of_employees = 0
    raise_amount = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        Employee.number_of_employees += 1

    def fullname(self):
        return f"{self.first} {self.last}"

    def apply_raise(self):
        self.pay = int(self.pay * Employee.raise_amount)

    @classmethod
    def set_raise_amount(cls, amount):
        cls.raise_amount = amount

    @classmethod
    def from_string(cls, emp_string):
        first, last, pay = emp_string.split("-")
        return cls(first, last, pay)

    @staticmethod
    def is_workday(day):
        if day.weekday() == 5 or day.weekday() == 6:
            return False
        return True


emp_1 = Employee("Sachin", "Naik",100000)
print(f" First Name : {emp_1.first}, Last Name : {emp_1.last}, Payment : {emp_1.pay}")
print(f"Full Name : {emp_1.fullname()}")

emp_2 = Employee("Rahul", "Dravid",96000)
print(f" First Name : {emp_2.first}, Last Name : {emp_2.last}, Payment : {emp_2.pay}")
print(f"Full Name : {emp_2.fullname()}")

print(Employee.fullname(emp_1))
print(Employee.fullname(emp_2))
emp_1.apply_raise()
print(emp_1.pay)
emp_2.apply_raise()
print(emp_2.pay)
print(emp_1.__dict__)
print(emp_2.__dict__)
print(Employee.__dict__)

Employee.set_raise_amount(1.05)
print(Employee.raise_amount)
print(emp_1.raise_amount)
print(emp_2.raise_amount)

emp_str_1 = 'John-Doe-70000'
emp_str_2 = 'Mary-Doe-90000'

emp_3 = Employee.from_string(emp_str_1)
print(emp_3.__dict__)
emp_4 = Employee.from_string(emp_str_2)
print(emp_4.__dict__)

my_date = datetime.date(2016,7,10)
print(Employee.is_workday(my_date))

my_date = datetime.date(2016,7,11)
print(Employee.is_workday(my_date))
