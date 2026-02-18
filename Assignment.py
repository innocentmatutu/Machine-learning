from abc import ABC, abstractmethod

# 1. ABSTRACTION: Abstract Base Class
class Person(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def display_details(self):
        pass

# 2. INHERITANCE: Student inherits from Person
class Student(Person):
    def __init__(self, student_id, name, course, marks):
        super().__init__(name)
        # 3. ENCAPSULATION: Private attributes (denoted by __)
        self.__student_id = student_id
        self.__course = course
        self.__marks = marks

    # Getters and Setters for Encapsulation
    def get_marks(self):
        return self.__marks

    def set_marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
        else:
            print("Invalid marks! Must be between 0 and 100.")

    # Functional Requirement: Calculate Grade
    def calculate_grade(self):
        if self.__marks >= 70: return "A"
        elif self.__marks >= 60: return "B"
        elif self.__marks >= 50: return "C"
        else: return "Fail"

    # 4. POLYMORPHISM: Overriding the abstract method
    def display_details(self):
        print(f"\n--- Student Record: {self.name} ---")
        print(f"ID:      {self.__student_id}")
        print(f"Course:  {self.__course}")
        print(f"Marks:   {self.__marks}")
        print(f"Grade:   {self.calculate_grade()}")
        print("-" * 30)

# 5. APPLICATION CLASS (Main Logic)
def main():
    # Creating student objects
    students = [
        Student("PY001", "Alice Tech", "Python Engineering", 82),
        Student("PY002", "Bob Coder", "Data Science", 55),
        Student("PY003", "Charlie Dev", "Web Development", 45)
    ]

    print("Executing Student Management System...")
    
    # Displaying all students
    for s in students:
        s.display_details()

if __name__ == "__main__":
    main()
