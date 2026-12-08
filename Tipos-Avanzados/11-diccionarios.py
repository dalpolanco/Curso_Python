punto = { "x": 25, "y": 50}
print(punto["x"])
print(punto["y"])

punto ["z"] = 25

print(punto.get("x"))
print(punto.get("lala"))
print(punto.get("lala", 97))

