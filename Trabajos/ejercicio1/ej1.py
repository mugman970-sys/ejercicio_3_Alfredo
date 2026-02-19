def data():
  x = int(input("Ingrese el valor de x: "))
  w = int(input("Ingrese el valor de w: "))
  l = int(input("Ingrese el valor de l: "))
  return x,w,l
def cal(x,w,l):
  m = x*w*(l-x)/l
  return m
def res(m):
  print("El máximo momento flexionante es: ",m)
def ejercicio1():
    x,w,l = data()
    m = cal(x,w,l)
    res(m)