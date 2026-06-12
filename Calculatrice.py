print("opérations")
print("1: addition")
print("2: soustraction")
print("3: multiplication")
print("4: division")
print("5: exit")
operation= input ("Choississez une opération: ")
while (operation != "5"):
    number1= float(input("Entrer un premier nombre: "))
    number2= float(input("Entrer un deuxième nombre: "))
    if (operation == "1"):
        result = number1 + number2
        print(result)
    elif (operation == "2"):
        result = number1 - number2
        print(result)
    elif (operation == "3"):
        result = number1 * number2
        print(result)
    elif (operation == "4"):
        if number2 == 0:
            print("Erreur : division par zéro impossible")
        else:
            result = number1 / number2
            print(result)
    else:
        print("Entrer invalide, veuillez réessayer")
    operation= input ("Choississez une opération: ")
