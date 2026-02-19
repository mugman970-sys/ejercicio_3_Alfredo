def data():
  m = int(input("Ingrese el valor de millas: "))
  return m
def cal(m):
  k = m*1.609344
  return k
def res(k):
  print("Km = ",k)
def ejercicio3():
    m = data()
    k = cal(m)
    res(k)