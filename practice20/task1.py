print("Naumchuk Vladyslava, IT-31")


class Person:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def describe(self):
        return f"{self.name} {self.surname}"


class Student(Person):
    def __init__(self, name, surname, group):
        super().__init__(name, surname)
        self.group = group

    def describe(self):
        return f"{super().describe()}, {self.group}"


class GroupLeader(Student):
    def __init__(self, name, surname, group, phone):
        super().__init__(name, surname, group)
        self.phone = phone

    def describe(self):
        return f"{super().describe()}, group leader, {self.phone}"


student = Student("Vladyslava", "Naumchuk", "IT-31")

leader = GroupLeader(
    "Andriy",
    "Gordiy",
    "IT-31",
    "+380 93 598 20 40"
)

print(student.describe())
print(leader.describe())