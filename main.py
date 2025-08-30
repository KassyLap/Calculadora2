from sumar import FuncionSumar 
from restar import FuncionRestar
from multiplicacion import FuncionMultiplicar
from dividir import FuncionDividir
from sumaAvanzada import FuncionSumaAvanzadaNdigitos

while True:
    print("Bienvenido a la calculador mas avanzada del planeta\n")
    print("-------------Menu------------- ")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")   
    print("5. Suma Avanzada")
    print("6. Salir")

    opcionMenu = int(input("Seleccione una opcion: "))

    if opcionMenu == 1:
        print("Has seleccionado la opcion de Suma")
        numero1 = int(input("Ingrese el primer numero: "))
        numero2 = int(input("Ingrese el segundo numero: "))

        resultado = FuncionSumar(numero1, numero2)
        
        print("El resultado de la suma es: " + str(resultado))
        input("Presione una tecla para continuar")

    elif opcionMenu == 2:
        print("Has seleccionado la opcion de Resta")
        numero1 = int(input("Ingrese el primer numero: "))
        numero2 = int(input("Ingrese el segundo numero: "))

        resultado = FuncionRestar(numero1, numero2)
        
        print("El resultado de la resta es: " + str(resultado))
        input("Presione una tecla para continuar")

    elif opcionMenu == 3:
        print("Has seleccionado la opcion de Multiplicacion")
        numero1 = int(input("Ingrese el primer numero: "))
        numero2 = int(input("Ingrese el segundo numero: "))

        resultado = FuncionMultiplicar(numero1, numero2)
        
        print("El resultado de la multiplicacion es: " + str(resultado))
        input("Presione una tecla para continuar")

    elif opcionMenu == 4:
        print("Has seleccionado la opcion de Division")
        numero1 = int(input("Ingrese el primer numero: "))
        numero2 = int(input("Ingrese el segundo numero: "))

        if numero2 == 0:
            print("No se puede dividir entre 0")
        else:
            resultado = FuncionDividir(numero1, numero2)
            print("El resultado de la division es: " + str(resultado))
        
        input("Presione una tecla para continuar")

    elif opcionMenu == 5:
        print("Has seleccionado la opcion de Suma Avanzada")
        cantidadNumeros = int(input("Ingrese la cantidad de numeros a sumar: "))
        numeros = []

        for i in range(cantidadNumeros):
            numero = int(input("Ingrese el numero " + str(i+1) + ": "))
            numeros.append(numero)

        sumaTotal = FuncionSumaAvanzadaNdigitos(*numeros)

        print("El resultado de la suma avanzada es: " + str(sumaTotal))
        input("Presione una tecla para continuar")


    elif opcionMenu == 6:
        print("Gracias por usar la calculadora, hasta luego!")
        break
