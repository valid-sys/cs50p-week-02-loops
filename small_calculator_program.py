def main():
    while True:
        num1 = float(input("whats the 1st number?: "))
        num2 = float(input("whats the 2nd number?: "))
        result = math_calculator(num1,num2)
        print(result)

        again = input("Try again? Y/N ").lower().strip()
        if not again.lower().startswith('y'):
            break


def math_calculator(num1,num2):
    op = input("Available operations are : + or * or ** or % , choose one: ").strip()
    if op == "+":
        return num1 + num2
    elif op == "-":
        return num1 - num2
    elif op == "*":
        return  num1 * num2
    elif op == "/":
        return num1 / num2
    elif op == "%":
        return num1 % num2
    elif op == "**":
        return num1 ** num2
    else:
        return " Try an available operations from the list " 


if __name__=="__main__":
   main()
