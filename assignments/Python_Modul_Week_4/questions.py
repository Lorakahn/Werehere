class Rectangle:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

    def area(self) -> int:
        return self.width * self.height

    def perimeter(self) -> int:
        return 2 * (self.width + self.height)


rectangle = Rectangle(5, 7)
print(f"Area: {rectangle.area()}")
print(f"Perimeter: {rectangle.perimeter()}")




class School:
    def __init__(self, name: str, foundation_year: int):
        self.name = name
        self.foundation_year = foundation_year
        self.students = []
        self.teachers = {}

    def add_new_student(self, student_name: str, class_name: str) -> None:
        self.students.append({"name": student_name, "class": class_name})

    def add_new_teacher(self, teacher_name: str, branch: str) -> None:
        self.teachers[teacher_name] = branch

    def view_student_list(self) -> None:
        print(f"Students of {self.name}:")
        if not self.students:
            print("  No students enrolled.")
        for student in self.students:
            print(f"  {student['name']} - Class {student['class']}")

    def view_teacher_list(self) -> None:
        print(f"Teachers of {self.name}:")
        if not self.teachers:
            print("  No teachers working.")
        for teacher_name, branch in self.teachers.items():
            print(f"  {teacher_name} - {branch}")


school = School("Sunrise High School", 1985)
school.add_new_student("Ali Yilmaz", "9A")
school.add_new_student("Ayse Demir", "10B")
school.add_new_student("Mehmet Kaya", "11C")
school.add_new_teacher("Fatma Sahin", "Mathematics")
school.add_new_teacher("Ahmet Celik", "Physics")

print(f"{school.name} (founded {school.foundation_year})\n")
school.view_student_list()
print()
school.view_teacher_list()



class Shape:
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height


class Rectangle(Shape):
    def calculate_area(self) -> float:
        return self.width * self.height


class Square(Shape):
    def __init__(self, side: float):
        super().__init__(side, side)

    def calculate_area(self) -> float:
        return self.width ** 2


rectangle = Rectangle(5, 7)
square = Square(4)

print(f"Rectangle: width={rectangle.width}, height={rectangle.height}, area={rectangle.calculate_area()}")
print(f"Square: width={square.width}, height={square.height}, area={square.calculate_area()}")


class Vehicle:
    def __init__(self, make: str, model: str, year: int):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self) -> None:
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")


class OffRoadVehicle(Vehicle):
    def __init__(self, make: str, model: str, year: int, four_wheel_drive: bool):
        super().__init__(make, model, year)
        self.four_wheel_drive = four_wheel_drive

    def display_info(self) -> None:
        super().display_info()
        print(f"Four-wheel drive: {'Yes' if self.four_wheel_drive else 'No'}")


class SportsCar(Vehicle):
    def __init__(self, make: str, model: str, year: int, max_speed: int):
        super().__init__(make, model, year)
        self.max_speed = max_speed

    def display_info(self) -> None:
        super().display_info()
        print(f"Max speed: {self.max_speed} km/h")


vehicle = Vehicle("Toyota", "Corolla", 2020)
suv = OffRoadVehicle("Jeep", "Wrangler", 2022, True)
sports_car = SportsCar("Porsche", "911", 2023, 330)

for car in [vehicle, suv, sports_car]:
    print(f"--- {type(car).__name__} ---")
    car.display_info()
    print()



class Customer:
    def __init__(self, name: str, surname: str, tc_identification: str, phone: str):
        self.name = name
        self.surname = surname
        self.tc_identification = tc_identification
        self.phone = phone

    def display_information(self) -> None:
        print(f"Name: {self.name}")
        print(f"Surname: {self.surname}")
        print(f"TR ID number: {self.tc_identification}")
        print(f"Phone: {self.phone}")


class Account:
    def __init__(self, customer: Customer, account_number: str, balance: float = 0):
        self.customer = customer
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.balance += amount
        print(f"Deposited {amount:.2f} TL.")
        return True

    def money_check(self, amount: float) -> bool:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.balance:
            print(f"Insufficient balance: cannot withdraw {amount:.2f} TL "
                  f"(available: {self.balance:.2f} TL).")
            return False
        self.balance -= amount
        print(f"Withdrew {amount:.2f} TL.")
        return True

    def display_balance(self) -> None:
        print(f"Account {self.account_number} balance: {self.balance:.2f} TL")


customer = Customer("Ayse", "Yilmaz", "12345678901", "0532 123 45 67")
account = Account(customer, "TR-0001")

print("--- Customer information ---")
account.customer.display_information()

print("\n--- Account operations ---")
account.display_balance()
account.deposit(1000)
account.display_balance()
account.money_check(300)
account.display_balance()
account.money_check(5000)
account.display_balance()
account.deposit(-50)