def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    try:
        return x / y
    except ZeroDivisionError:
        return "⚠️ Cannot divide by zero!"

def power(x, y):
    return x ** y

def main():
    while True:
        print("\n✨ --- Python Calculator --- ✨")
        print("1️⃣  Add")
        print("2️⃣  Subtract")
        print("3️⃣  Multiply")
        print("4️⃣  Divide")
        print("5️⃣  Power (x^y)")
        print("6️⃣  Exit")

        choice = input("👉 Enter a choice (1-6): ")

        if choice in ["1", "2", "3", "4", "5"]:
            try:
                num1 = float(input("🔢 Enter first number: "))
                num2 = float(input("🔢 Enter second number: "))
            except ValueError:
                print("⚠️ Invalid input! Please enter numbers only.")
                continue

            if choice == "1":
                print(f"✅ Result: {num1} + {num2} = {add(num1, num2)}")
            elif choice == "2":
                print(f"✅ Result: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == "3":
                print(f"✅ Result: {num1} × {num2} = {multiply(num1, num2)}")
            elif choice == "4":
                print(f"✅ Result: {num1} ÷ {num2} = {divide(num1, num2)}")
            elif choice == "5":
                print(f"✅ Result: {num1} ^ {num2} = {power(num1, num2)}")

        elif choice == "6":
            print("👋 Exiting Calculator... Goodbye!")
            break
        else:
            print("⚠️ Invalid choice, please select between 1–6.")


if __name__ == "__main__":
    main()
