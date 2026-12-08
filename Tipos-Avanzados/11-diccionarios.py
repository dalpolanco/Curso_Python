punto = { "x": 25, "y": 50}
print(punto)
print(punto["x"]) ##para acceder a un valor del diccionario
print(punto["y"]) ##para acceder a un valor del diccionario

punto ["z"] = 25
print(punto)

print(punto.get("x"))   ##para acceder a un valor del diccionario
print(punto.get("lala"))
print(punto.get("lala", 97))

usuarios = [
    {"id": 1, "nombre": "Chanchito"},
    {"id": 2, "nombre": "Feliz"},
    {"id": 3, "nombre": "Nicolas"},
    {"id": 4, "nombre": "Felipe"},
]

for usuario in usuarios:
    print(usuario["nombre"])