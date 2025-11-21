# Miguel Tumay y Camilo Barreto

# 1. Creamos la lista vacia denominadas aprendices y edades
aprendices = []
edades = []

# 2. Imprimir las listas
cantidad = int(input("¿Cuántos aprendices deseas ingresar? "))

for i in range(cantidad):
    nombre = input("Ingresa el nombre del aprendiz: ")
    edad = int(input("Ingresa la edad del aprendiz: "))

    aprendices.append(nombre)
    edades.append(edad)

print("\nLISTAS COMPLETAS")
print("Aprendices:", aprendices)
print("Edades:", edades)

# 3. Mostrar el aprendiz con mayor edad
mayor_edad = max(edades)                     # mayor número
posicion_mayor = edades.index(mayor_edad)    # posición en la lista
print("\nEl aprendiz con mayor edad es:", aprendices[posicion_mayor], "con", mayor_edad, "años")

# 4. Insertar nombre de la instru en posición 1, listo
instructora = input("\nIngresa el nombre de la instructora: ")
aprendices.insert(1, instructora)
print("Lista con instructora en posición 1:", aprendices)

# 5. Ahora, contamos cuántos aprendices tienen 18 años
cantidad_18 = edades.count(18)
print("\nAprendices con 18 años:", cantidad_18)

# 6. Aqui agregamos un aprendiz “x” al final de la lista
aprendices.append("x")
print("Lista con aprendiz 'x' agregado:", aprendices)

# 7. Borrar el nombre de la instruc de la lista
aprendices.remove(instructora)
print("Lista sin la instructora:", aprendices)

# 8. Indicamos un dato a buscar y esta parte fue muy complicada por el uso del if
buscar = input("\nEscribe el nombre que quieres buscar en la lista: ")

if buscar in aprendices:
    print("El aprendiz", buscar, "SÍ está en la lista.")
else:
    print("El aprendiz", buscar, "NO está en la lista.")

# 9. Mostramos los primeros 10 aprendices
print("\nPrimeros 10 aprendices:", aprendices[:10])

# 10. Mostramos los últimos 10 aprendices
print("Últimos 10 aprendices:", aprendices[-10:])

# 11. Mostramos del elemento 10 al elemento 20
print("Aprendices del índice 10 al 20:", aprendices[10:21])

# 12. Mostramos elementos cuyo índice sea PAR ya el final si fue sencillo al inicio pues hicimos ejercicios con el % que es division segun "residuo" del 0 y 1 T/F pero hacer iteracion...
print("\nAprendices con índice PAR:")
for i in range(len(aprendices)):
    if i % 2 == 0:
        print("Índice", i, "->", aprendices[i])
