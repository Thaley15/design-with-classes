"""File: student.py
Resources to manage a student's name and test scores.
"""


class Student(object):
    """Represents a student."""

    def __init__(self, name, number):
        """Constructor: sets the name and the given number of scores to 0."""
        self.name = name
        self.scores = []
        for count in range(number):
            self.scores.append(0)

    def getName(self):
        """Returns the student's name."""
        return self.name

    def setScore(self, i, score):
        """Resets the ith score, counting from 1."""
        self.scores[i - 1] = score

    def getScore(self, i):
        """Returns the ith score, counting from 1."""
        return self.scores[i - 1]

    def getAverage(self):
        """Returns the average score."""
        return sum(self.scores) / len(self.scores)

    def getHighScore(self):
        """Returns the highest score."""
        return max(self.scores)

    def __str__(self):
        """Returns the string representation of the student."""
        return "Name: " + self.name + "\nScores: " + \
               " ".join(map(str, self.scores))

    # ----- Comparison methods: compare two students by name -----

    def __eq__(self, other):
        """Tests for equality: True if the two names are the same."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.name == other.name

    def __lt__(self, other):
        """Tests for less than: True if this name comes before the other's."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.name < other.name

    def __ge__(self, other):
        """Tests for greater than or equal to."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.name >= other.name


def main():
    """Tests all of the comparison operators."""
    ann = Student("Ann", 5)
    bob = Student("Bob", 5)
    ann2 = Student("Ann", 5)

    print("Ann vs Bob")
    print("Ann == Bob:", ann == bob, "(expected False)")
    print("Ann != Bob:", ann != bob, "(expected True)")
    print("Ann <  Bob:", ann < bob, "(expected True)")
    print("Ann <= Bob:", ann <= bob, "(expected True)")
    print("Ann >  Bob:", ann > bob, "(expected False)")
    print("Ann >= Bob:", ann >= bob, "(expected False)")

    print("\nBob vs Ann")
    print("Bob == Ann:", bob == ann, "(expected False)")
    print("Bob <  Ann:", bob < ann, "(expected False)")
    print("Bob >  Ann:", bob > ann, "(expected True)")
    print("Bob >= Ann:", bob >= ann, "(expected True)")

    print("\nAnn vs another student named Ann")
    print("Ann == Ann:", ann == ann2, "(expected True)")
    print("Ann != Ann:", ann != ann2, "(expected False)")
    print("Ann <  Ann:", ann < ann2, "(expected False)")
    print("Ann <= Ann:", ann <= ann2, "(expected True)")
    print("Ann >  Ann:", ann > ann2, "(expected False)")
    print("Ann >= Ann:", ann >= ann2, "(expected True)")


if __name__ == "__main__":
    main()
