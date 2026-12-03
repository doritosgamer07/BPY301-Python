while True:
    number1 = input("enter first number: ")
    if not number1.isdigit():
        continue

    operator = input("enter operator: ").strip()

    number2 = input("enter second number: ")
    if not number2.isdigit():
            continue
    
    result = 0
    number1 = int(number1)
    number2 = int(number2)

    print(number1)
    print(operator)
    print(number2)

    if operator == "+":
        result = number1 + number2
    elif operator == "-":
        result = number1 - number2
    elif operator == "*":
        result = number1 * number2
    else:
        if number2 == 0:
            continue
        result = number1 / number2


    print(result)
    break