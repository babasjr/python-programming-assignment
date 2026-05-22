# Simple Calculator Program

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero!"
    return x / y

def main():
    print("=== Simple Calculator ===")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    
    while True:
        try:
            choice = int(input("\nChoose operation (1-4): "))
            if choice < 1 or choice > 4:
                print("Invalid choice! Please select 1-4.")
                continue
            
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            
            if choice == 1:
                result = add(num1, num2)
                print(f"Result = {result}")
            elif choice == 2:
                result = subtract(num1, num2)
                print(f"Result = {result}")
            elif choice == 3:
                result = multiply(num1, num2)
                print(f"Result = {result}")
            elif choice == 4:
                result = divide(num1, num2)
                print(f"Result = {result}")
            
            if input("\nContinue? (yes/no): ").strip().lower() != 'yes':
                print("Goodbye!")
                break
        except ValueError:
            print("Invalid input! Please enter numbers.")

if __name__ == "__main__":
    main()
