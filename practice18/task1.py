print("Naumchuk Vladyslava, IT-31")


class Student:
    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year

    def full_name(self):
        return f"{self.name} {self.surname}"

    def age(self, year):
        return year - self.birth_year

    def card(self):
        return (
            "+---------------------+\n"
            f"| {self.full_name():<19} |\n"
            f"| group: {self.group:<12} |\n"
            f"| age in 2026: {self.age(2026):<8} |\n"
            "+---------------------+"
        )


student1 = Student("Vladyslava", "Naumchuk", "IT-31", 2009)

name = input("Enter another student's name: ")
surname = input("Enter another student's surname: ")
birth_year = int(input("Enter birth year: "))

student2 = Student(name, surname, "IT-31", birth_year)

print(student1.card())
print(student2.card())