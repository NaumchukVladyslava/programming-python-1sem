print("Naumchuk Vladyslava, IT-31")


class Person:
    pass


class Student(Person):
    pass


class GroupLeader(Student):
    pass


student = Student()
leader = GroupLeader()

classes = [Person, Student, GroupLeader]

print("\nISINSTANCE:")

for obj_name, obj in [("student", student), ("leader", leader)]:
    for cls in classes:
        print(f"{obj_name} is {cls.__name__}: {isinstance(obj, cls)}")


print("\nISSUBCLASS:")

for child in classes:
    for parent in classes:
        print(
            f"{child.__name__} is subclass of "
            f"{parent.__name__}: {issubclass(child, parent)}"
        )


print("\nMRO:")
print([cls.__name__ for cls in GroupLeader.__mro__])