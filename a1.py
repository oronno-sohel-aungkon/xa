
class Person(object):
   
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber

    def display(self):
        print(self.name)
        print(self.idnumber)


class Employee(Person):
    def __init__(self, name, idnumber):
        
        super().__init__(name, idnumber)

 


emp1 = Employee("arman", 4124129)

emp1.display()