# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<10}{type(self).__name__:<20}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + (self.hra_pct + self.da_pct) / 100) + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)


def main():
    staff = [
        FullTimeEmployee(101, "Amit", "CS", 50000, 20, 10, 5000),
        FullTimeEmployee(102, "Neha", "Maths", 60000, 25, 12, 8000),
        PartTimeEmployee(201, "Ravi", "Physics", 500, 80),
        PartTimeEmployee(202, "Sita", "CS", 600, 60),
        Intern(301, "Karan", "Admin", 12000, 90),
        Intern(302, "Pooja", "Library", 10000, 75),
    ]
    print(f"{'ID':<6}{'Name':<12}{'Dept':<10}{'Type':<20}{'Salary':>12}")
    print("-" * 60)
    total = 0
    for e in staff:  # polymorphism
        sal = e.calculate_salary()
        total += sal
        print(f"{e.display_info()}{sal:>12,.2f}")
    print("-" * 60)
    print(f"{'Total monthly expenditure':<48}{total:>12,.2f}")


if __name__ == "__main__":
    main()
