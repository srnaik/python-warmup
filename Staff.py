
class Staff:
    raise_amount = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay

    @property
    def email(self):
        return '{}{}@email.com'.format(self.first, self.last)

    @property
    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    @fullname.setter
    def fullname(self,name):
        first, last = name.split(' ')
        self.first = first
        self.last = last

    @fullname.deleter
    def fullname(self):
        print('Delete Name!')
        self.first = None
        self.last = None

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount)

    def __repr__(self):
        return f"{self.first} {self.last}"

    def __str__(self):
        return f"{self.first} {self.last}"

class Developer(Staff):
    def __init__(self, first,last,pay,prog_lang):
        super().__init__(first,last,pay)
        self.prog_lang = prog_lang

class Manager(Staff):
    def __init__(self,first,last,pay,reportees=None):
        super().__init__(first,last,pay)
        if reportees is None:
            self.reportees = []
        else:
            self.reportees = reportees

    def add_emp(self,emp):
        if emp not in self.reportees:
            self.reportees.append(emp)

    def remove_emp(self,emp):
        if emp in self.reportees:
            self.reportees.remove(emp)

    def print_emps(self):
        for emp in self.reportees:
            print(f"{emp.first} {emp.last}")

dev_1 = Developer('Sachin', 'Naik',100000,'Python')
dev_2 = Developer('Rahul', 'Dravid',115000, 'Java')
print(dev_1.__dict__)
print(dev_2.__dict__)
print(dev_2.email)
print(dev_1.email)

dev_1.fullname = 'Saurav Ganguly'
print(dev_1.fullname)
print(dev_1.email)

mgr_1 = Manager('Kapil','Dev',130000,[dev_1])
print(mgr_1.__dict__)

mgr_1.add_emp(dev_2)
print(mgr_1.print_emps())
print(mgr_1.email)

print(isinstance(mgr_1,Manager))
print(isinstance(mgr_1,Developer))
print(isinstance(mgr_1,Staff))

print(issubclass(Manager,Staff))
print(issubclass(Developer,Staff))
print(issubclass(Developer,Manager))

print(dev_1)

del dev_1.fullname

print(dev_1.fullname)