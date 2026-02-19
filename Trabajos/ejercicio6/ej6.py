def data():
 x = float(input("Escriba un número: "))
 y = float(input("Escriba otro número: "))
 return x,y
def cal(x,y):
  if x>y:
    z = x-y
  else:
    z = y-x
  return z
def res(z,x,y):
  print("la distancia entre",x,"y",y,"es",z)
def ejercicio6():
    x,y = data()
    z = cal(x,y)
    res(z,x,y)