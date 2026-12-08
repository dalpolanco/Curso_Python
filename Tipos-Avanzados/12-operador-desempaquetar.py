lista = [1, 2, 3, 4]  #lista
print(lista)  # Esto imprimirá: [1, 2, 3, 4]
print(*lista)  # Esto imprimirá: 1 2 3 4



lista = (1, 2, 3, 4)  #tuplas
print(lista)  # Esto imprimirá: [1, 2, 3, 4]
print(*lista)  # Esto imprimirá: 1 2 3 4



lista1 = [1, 2, 3, 4]
lista2 = [5, 6]

combinada = [*lista1, *lista2]  # Esto combina las dos listas en una sola
print(combinada)  # Esto imprimirá: [1, 2, 3, 4, 5, 6]


punto1 = {"x": 19}
punto2 = {"y": 15}

nuevopunto = {**punto1, **punto2}  # Esto combina los dos diccionarios en uno solo
print(nuevopunto)  # Esto imprimirá: {'x': 19, 'y': 15}