# Name: Shashank Sahu
# Unit: 1
# Question: 1.1
# Topic: Menu-Driven Number Theory & Pattern Suite
while True:

    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Number and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    # 1. Prime Number and Prime Factors
    if choice == 1:

        num = int(input("Enter a number: "))

        if num < 2:
            print("Not a Prime Number")
        else:
            is_prime = True

            for i in range(2, num):
                if num % i == 0:
                    is_prime = False
                    break

            if is_prime:
                print(num, "is a Prime Number")
            else:
                print(num, "is not a Prime Number")

        print("Prime Factors:")

        n = num
        for i in range(2, n + 1):
            while n % i == 0:
                print(i, end=" ")
                n = n // i

        print()

    # 2. Armstrong and Palindrome
    elif choice == 2:

        num = int(input("Enter a number: "))

        if num < 0:
            print("Negative numbers are not considered here.")
            continue

        # Armstrong Number
        temp = num
        digits = len(str(num))
        total = 0

        while temp > 0:
            digit = temp % 10
            total = total + digit ** digits
            temp = temp // 10

        if total == num:
            print(num, "is an Armstrong Number")
        else:
            print(num, "is not an Armstrong Number")

        # Palindrome Number
        reverse = int(str(num)[::-1])

        if reverse == num:
            print(num, "is a Palindrome Number")
        else:
            print(num, "is not a Palindrome Number")

    # 3. GCD and LCM
    elif choice == 3:

        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x = abs(a)
        y = abs(b)

        while y != 0:
            x, y = y, x % y

        gcd = x

        if a == 0 or b == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    # 4. Numeric Pyramid Pattern
    elif choice == 4:

        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number of rows.")
            continue

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end="")
            print()

    # 5. Future Option
    elif choice == 5:
        pass

    # 6. Exit
    elif choice == 6:
        print("Program Exited Successfully!")
        break

    else:
        print("Invalid Choice! Try Again.")
        continue