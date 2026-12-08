from collections import deque

# #lista = [1, 2, 3, 4]

fila = deque([1, 2])
fila.append(3)
fila.append(4)
fila.append(5)

print(fila)
fila.popleft() #elimina el primer elemento de la fila
print(fila)

if not fila: #si la fila esta vacia
    print("La fila esta vacia")
