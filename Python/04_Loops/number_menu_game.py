total = 0

while True:
    print("\n--- Number Toolkit ---")
    print("1. Add a number to running total")
    print("2. Show multiplication table")
    print("3. Show total")
    print("4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        total += float(input("Number to add: "))
    elif choice == "2":
        n = int(input("Table of: "))
        for i in range(1, 11):
            print(f"{n} x {i} = {n * i}")
    elif choice == "3":
        print(f"Running total: {total}")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
