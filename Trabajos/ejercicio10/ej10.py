def data():
  altura = int(input("Ingrese la altura del triángulo: "))
  return altura

def triangulo(altura):
  for i in range(1, altura + 1):
    print('0' * i)
def ejercicio10():
    altura = data()
    triangulo(altura)