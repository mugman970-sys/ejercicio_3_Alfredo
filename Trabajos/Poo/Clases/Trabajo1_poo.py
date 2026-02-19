import math
class Ejercicio1():
    def __int__(self):
        self.a = 0
        self.b = 0
        self.c = 0
        self.x = 0
    def data(self):
        self.a = int(input("Ingrese el valor de a: "))
        self.b = int(input("Ingrese el valor de b: "))
        self.c = int(input("Ingrese el valor de c: "))
    def cal(self):
        self.x = self.a*self.b*(self.c-self.a)/self.c
    def res(self):
        print("El máximo momento flexionante es: ",self.x)