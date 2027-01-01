import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--number1", help="First Number", required=True)
    parser.add_argument("--number2", help="Second Number", required=True)
    parser.add_argument("operation", help="Please select one operation from +, -, *, /", choices=["+", "-", "*", "/"])

    args = parser.parse_args()

    number1 = int(args.number1) 
    number2 = int(args.number2) 
    operation = args.operation
    result = None

    match operation:
        case "+":
            result = number1 + number2
        case "-":
            result = number1 - number2 if number1 > number2 else number2 - number1
        case "*":
            result = number1 * number2
        case "/":
            if number2 == 0:
                print("Error: Division by zero is not allowed.")
                exit(1)
            result = number1 / number2
        case "_":
            result = "Unknown operation"

    print(f"Result: {result}")

