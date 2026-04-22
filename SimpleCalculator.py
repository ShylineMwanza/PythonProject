def add(x, y): return x + y
def sub(x, y): return x - y
def mul(x, y): return x * y
def div(x, y):
    if y == 0:
        return "Error: Divide by zero"
    return x / y

def main():
    while True:
        print("\n--- Calculator ---")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        choice = input("Choose: ")
        if choice == '5': break

        try:
            x = float(input("Num 1: "))
            y = float(input("Num 2: "))
            if choice == '1': print(f"Result: {add(x, y)}")
            elif choice == '2': print(f"Result: {sub(x, y)}")
            elif choice == '3': print(f"Result: {mul(x, y)}")
            elif choice == '4': print(f"Result: {div(x, y)}")
            else: print("Invalid choice")
        except ValueError:
            print("Invalid input")

if __name__ == "__main__":
    main()