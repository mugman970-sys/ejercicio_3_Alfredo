import math
def data():
  r = int(input("Ingrese el valor de r: "))
  return r
def cal(r):
  c = 2*math.pi*r
  return c
def res(c):
  print("La circunferencia es: ",c)
def ejercicio2():
    r = data()
    c = cal(r)
    res(c)