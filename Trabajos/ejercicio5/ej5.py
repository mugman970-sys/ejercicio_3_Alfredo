def menu():
  print("Este programa permite: ")
  print("a. Convertir litros en galones y pintas. ")
  print("b. Convertir galones y pintas en litros.")
  opcion = input("Elija una opción: ")
  return opcion
def decicion(opcion):
  L = 0
  Gl = 0
  P = 0
  if opcion == "a":
    L = int(input("Número de litros: "))
  elif opcion == "b":
    Gl = int(input("Número de galones: "))
    P = int(input("Número de pintas: "))
  else:
    print("Debe escribir a o b.")
  return L,Gl,P
def cal(L,Gl,P,opcion):
  l = 0
  pl = 0
  gl = 0
  if opcion == "a":
    gl = L*0.2
    pl = L*0.16
    print(L," litros son ",gl," galones y ",pl," pintas.")
  elif opcion == "b":
    l = (Gl*8*0.56825) + (P*0.56825)
    print(Gl," galones y ",P," pintas son ",l," litros.")
def ejercicio5():
    opcion = menu()
    L,Gl,P,opcion = decicion(opcion)
    cal(L,Gl,P)