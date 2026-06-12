class Employee:
    __salary = 5000

    def add_salary(self):
        self._salary += 10000
        print(f"Increment Salary: {self._salary}")
   

    def remove_salary(self):
        self._salary -=5000
        print(f"Decrement Salary: {self._salary}")

    def get_salary(self):
        print(f"Total Salary : {self_salary}")




#object
id = Employee()
id.add_salary()
id.remove_salary()
id.get_salary()