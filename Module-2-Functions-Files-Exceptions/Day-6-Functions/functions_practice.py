"""Day 6: Functions, parameters, return values, lambda, list comprehensions."""


def greet():
    print("Welcome to Codomax Digital")


def greet_person(name):
    print(f"Hello, {name}!")


def add(a, b):
    return a + b


def student_details(name, course="MCA"):
    return f"Name: {name}, Course: {course}"


def total_marks(*marks):
    return sum(marks)


def show_profile(**details):
    for key, value in details.items():
        print(f"{key}: {value}")


def main():
    greet()
    greet_person("Deep")

    print("Addition:", add(10, 20))
    print(student_details("Deep"))
    print(student_details("Riya", "BCA"))

    print("Total marks:", total_marks(78, 85, 91))
    show_profile(name="Deep", course="MCA", city="Ahmedabad")

    square = lambda number: number ** 2
    print("Square using lambda:", square(6))

    numbers = [1, 2, 3, 4, 5, 6]
    squares = [number ** 2 for number in numbers]
    even_numbers = [number for number in numbers if number % 2 == 0]

    print("Squares:", squares)
    print("Even numbers:", even_numbers)


if __name__ == "__main__":
    main()
