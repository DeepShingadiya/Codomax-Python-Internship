"""Day 9: Specific exceptions, else, finally, raise, and debugging."""


def divide_values():
    try:
        first = float(input("Enter numerator: "))
        second = float(input("Enter denominator: "))
        result = first / second
    except ValueError:
        print("Input error: enter valid numbers.")
    except ZeroDivisionError:
        print("Math error: denominator cannot be zero.")
    else:
        print("Result:", result)
    finally:
        print("Division attempt finished.")


def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if age < 18:
        return "Under 18"
    return "18 or above"


def main():
    divide_values()

    try:
        age = int(input("\nEnter age to validate: "))
        print(validate_age(age))
    except ValueError as error:
        print("Validation/input error:", error)

    # Debugging example: inspect values and use a breakpoint when needed.
    first = 10
    second = 20
    print("\nDebug values:", {"first": first, "second": second})
    print("Sum:", first + second)
    # Uncomment the next line when running with a debugger:
    # breakpoint()


if __name__ == "__main__":
    main()
