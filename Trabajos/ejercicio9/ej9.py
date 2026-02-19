def data():
  cantidad = float(input("Ingrese la cantidad a invertir: "))
  interes = float(input("Ingrese el interés anual (ej. 0.05 para 5%): "))
  años = int(input("Ingrese el número de años: ")) # Cast to int for range function
  return cantidad, interes, años

def cal_and_display(cantidad, interes, años):
  print("\nCapital obtenido cada año:")
  for i in range(1, años + 1):
    cantidad = cantidad * (interes + 1)
    print(f"Año {i}: {cantidad:.2f}")
  return cantidad

def ejercicio9():
    cantidad_inicial, interes_anual, num_años = data()
    capital_final = cal_and_display(cantidad_inicial, interes_anual, num_años)
    print(f"\nEl capital final después de {num_años} años es: {capital_final:.2f}")