
#Primer ejercicio

def primera():
 A = [1, 8, 3, 4, 5,6]
 repetidos = False

 for i in range(len(A)):
    for j in range(i + 1, len(A)):
        if A[i] == A[j]:
            repetidos = True
        if repetidos:
            print("tiene elementos repetidos")
        break
 if not repetidos:
       print("no tiene elementos repetidos")
 

#Segundo ejercicio
            
def segunda():
 B = ["unn", "zul", "lmn", "cil"]
 encontrada = False

 for palabra in B:
    c = 0
    for i in palabra:
        if i in "aeiouAEIOU":
            c = c + 1
    if c >= 2:
        print("Cadena con dos o mas vocales:", palabra)
        encontrada = True
        break

 if not encontrada:
    print("No existe")

#Tercer ejercicio

def tercero():
   lista1 = ["hola","dos","tres"]
   lista2= ["hola","dos","tres"]

   for i in lista1:
      if i not in lista2:
         print("elemento de lista 1 que no tiene la lista 2: ",i)
      else:
         print("tienen elementos iguales")
         break
    

#Cuarto ejercicio
 
def cuarto():
 C = [4, 28, 11, 16]
 suma = 0

 for i in C:
    suma = suma + i

 promedio = suma / len(C)
 print(" el promedio es:", promedio)



if "__main__"==__name__:
   primera()
   segunda()
   tercero()
   cuarto()

 

