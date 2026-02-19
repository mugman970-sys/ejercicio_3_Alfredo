def data():
  numero = int(input("Ingrese un número entero positivo: "))
  return numero
def cal(numero):
  for i in range(1,numero+1,2):
    print(i,end=",")
def res(numero):
  print(numero)
def ejercicio8():
    numero = data()
    cal(numero)
    res(numero)