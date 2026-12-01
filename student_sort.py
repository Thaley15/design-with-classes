"""File: student_sort.py
Shuffles a list of Student objects, sorts it, and displays each student.
"""

import random

from student import Student


def main():
    names = ["Zoe", "Ann", "Mike", "Carla", "Bob", "Diane"]
    students = []
    for name in names:
        s = Student(name, 3)
        for i in range(1, 4):
            s.setScore(i, random.randint(60, 100))
        students.append(s)

    random.shuffle(students)
    print("Shuffled order:")
    for s in students:
        print(s.getName(), end="  ")
    print("\n")

    students.sort()      # uses the __lt__ method to compare names
    print("After sort:")
    for s in students:
        print(s)
        print()


if __name__ == "__main__":
    main()
