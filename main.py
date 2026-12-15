# Main program that uses the mymath module
import mymath

while True:
    print("\n--- Math Module Menu ---")
    print("1-Factorial, 2-Prime check, 3-Reverse number, 4-Exit")
    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Goodbye!")
        break

    if choice not in ("1", "2", "3"):
        print("Invalid choice. Please select 1-4.")
        continue

    try:
        n = int(input("Enter a non-negative whole number: "))
        if n < 0:
            print("Please enter a non-negative number.")
            continue
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        continue

    if choice == "1":
        print(f"Factorial of {n} is {mymath.factorial(n)}")
    elif choice == "2":
        if mymath.is_prime(n):
            print(f"{n} is a prime number")
        else:
            print(f"{n} is not a prime number")
    else:
        print(f"Reverse of {n} is {mymath.reverse_number(n)}")
