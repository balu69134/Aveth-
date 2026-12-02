def main() -> None:
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    total = num1 + num2
    result = int(total) if total.is_integer() else total
    print(f"Sum: {result}")


if __name__ == "__main__":
    main()
