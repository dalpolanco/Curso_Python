mascotas = [
    "PELUSA",
    "WOLRF",
    "PULGA",
    "DOKI",
    "FELIPE",
    "PULGA",
    "WOLRF",
    "CHANCHITO FELIZ"
]

mascotas.insert(1, "MELVIN")
mascotas.append("CHANCHITO TRISTE")    

mascotas.remove("PULGA")
mascotas.pop(1)
del mascotas[0]
mascotas.clear()
print (mascotas)