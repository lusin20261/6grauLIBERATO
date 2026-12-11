print("=================================")
print("         MI CALCULADORA:         ")
print("=================================")


while True:
    print("")
    print("¿Que operacion deseas realizar?")
    print("1. sumar")
    print("2. restar")
    print("3. multiplicar")
    print("4. división")
    print("5. potencia")
    print("6. radicacion")
    print("7. salir")
    print("-------------------------------")

    opcion = input("elige una opción: ")

    if opcion == "1":
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la suma es:", num1 + num2)

    elif opcion == "2":
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la resta es:" , num1 - num2)

    elif opcion == "3":
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la multiplicación es:" , num1 * num2)

    elif opcion == "4":
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la division es:" , num1 / num2)

    elif opcion == "5":
        num1 = input("ingresa el primero número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la potencia es:" , num1 ** num2)

    elif opcion == "6":
        num1 = input("ingresa el primero número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la radicacion es:" , num1 **(1/num2))   

    elif opcion == "7":
        print("¡GRACIAS POR USAR LA CALCULADORA!")
        break

    else: 
        print("OPCION INCORRECTA. intenta nuevamente.")



    print("============================")
    print("       ¡HASTA PRONTO!       ")
    print("============================")

