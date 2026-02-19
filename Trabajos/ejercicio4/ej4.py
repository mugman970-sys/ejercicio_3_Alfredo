def data():
  f = int(input("Ingrese el valor de grados Farenheit: "))
  return f
def cal(f):
  c = (f-32)*5/9
  return c
def res(c):
  print("grados Centígrados = ",c)
def ejercicio4():
  f = data()
  c = cal(f)
  res(c)