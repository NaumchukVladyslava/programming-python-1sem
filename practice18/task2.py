print("Naumchuk Vladyslava, IT-31")


class Student:
    college = "FKTBP VNU"
    count = 0

    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year

        Student.count += 1

    def full_name(self):
        return f"{self.name} {self.surname}"


student1 = Student("Vladyslava", "Naumchuk", "IT-31", 2009)
student2 = Student("Test", "Student", "IT-31", 2008)

print("College through class:", Student.college)
print("College through student:", student1.college)

student1.college = "Another College"

print("Student 1 college:", student1.college)
print("Student 2 college:", student2.college)

print("Students count:", Student.count)

print("student1.__dict__:")
print(student1.__dict__)

print("Student.__dict__:")
print(Student.__dict__)