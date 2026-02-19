from Trabajos.Poo.Clases.Trabajo1_poo import Ejercicio1
from Trabajos.ejercicio1.ej1 import ejercicio1
from Trabajos.ejercicio2.ej2 import ejercicio2
from Trabajos.ejercicio3.ej3 import ejercicio3
from Trabajos.ejercicio4.ej4 import ejercicio4
from Trabajos.ejercicio5.ej5 import ejercicio5
from Trabajos.ejercicio6.ej6 import ejercicio6
from Trabajos.ejercicio7.ej7 import ejercicio7
from Trabajos.ejercicio8.ej8 import ejercicio8
from Trabajos.ejercicio9.ej9 import ejercicio9
from Trabajos.ejercicio10.ej10 import ejercicio10
from Trabajos.ejercicio11.ej11 import ejercicio11
def menuPrincipal():
    while True:
        print(":     Menu     :")
        print("1:  Ejercicio  1")
        print("2:  Ejercicio  2")
        print("3:  Ejercicio  3")
        print("4:  Ejercicio  4")
        print("5:  Ejercicio  5")
        print("6:  Ejercicio  6")
        print("7:  Ejercicio  7")
        print("8:  Ejercicio  8")
        print("9:  Ejercicio  9")
        print("10: Ejercicio 10")
        print("11: Ejercicio 11")
        print("12:  Poo Clases ")
        print("13:    Salir    ")
        op = int(input("Ingrese la opcion:"))
        match(op):
            case 1:
                ejercicio1()
                print()
            case 2:
                ejercicio2()
                print()
            case 3:
                ejercicio3()
                print()
            case 4:
                ejercicio4()
                print()
            case 5:
                ejercicio5()
                print()
            case 6:
                ejercicio6()
                print()
            case 7:
                ejercicio7()
                print()
            case 8:
                ejercicio8()
                print()
            case 9:
                ejercicio9()
                print()
            case 10:
                ejercicio10()
                print()
            case 11:
                ejercicio11()
                print()
            case 12:
                e1 = Ejercicio1()
                e1.data()
                e1.cal()
                e1.res()
            case 13:
                print("Bella chao")
                break
            case _:
                print("Ingresa un valor Correcto wey")
                print()