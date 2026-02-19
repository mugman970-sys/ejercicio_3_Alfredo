def limite_Fibonacci ():
  limite  = int(input("Ingrese el número hasta el cual generar la serie de Fibonacci: "))
  return limite

def Generar_Fibonacci (limite):
  a, b = 0, 1
  series = []
  while a <= limite:
    series.append(a)
    a, b = b, a + b
  return series

def Resultado_Fibonacci(series):
  print(",".join(map(str, series)))
# map(str, serie) toma cada elemento de la lista serie y lo convierte a una cadena de texto
# ejemplo:  [0, 1, 1, 2] > ['0', '1', '1', '2']
# ",".join(...) toma el resultado de map(str, serie) y une todos los elementos en una sola cadena
# separandolos por "," ejemplo: ['0', '1', '1', '2'] > 0,1,1,2
def ejercicio11():
    limite = limite_Fibonacci()
    series = Generar_Fibonacci(limite)
    Resultado_Fibonacci(series)