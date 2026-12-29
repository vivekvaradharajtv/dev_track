students = [
    {"id": 1, "name": "Alice", "age": 20},
    {"id": 2, "name": "Bob", "age": 22},
    {"id": 3, "name": "Charlie", "age": 21},
]


def find_by_id(student_id):
    for student in students:
        if student.get("id") == student_id:
            return student
    return None


# Output: [{'id': 2, 'name': 'Bob', 'age': 22}]


def safe_int(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


class Student:
    mark = 0  # This is a class-level attribute that is shared among all instances of the Student class. It is initialized to 0 and can be accessed using Student.mark or through an instance of the class. This attribute can be used to store a common value related to all students, such as a default mark or score.

    def __init__(
        self, student_id, name, age
    ):  # The parameters inside are the instance level attributes that will be used to create an instance of the Student class. The parameters are student_id, name, and age. These parameters will be assigned to the instance variables self.student_id, self.name, and self.age respectively. This allows each instance of the Student class to have its own unique values for these attributes.
        self.student_id = student_id
        self.name = name
        self.age = age


vivek = Student(
    4, "Vivek", 23
)  # This line creates an instance of the Student class named vivek. The constructor (__init__) is called with the arguments 4, "Vivek", and 23, which are assigned to the instance variables self.student_id, self.name, and self.age respectively. This means that the vivek object will have a student_id of 4, a name of "Vivek", and an age of 23.

print(vivek.name)
print(vivek.__dict__)
