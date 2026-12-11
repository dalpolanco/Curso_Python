class Perro:
    def __init__(self, nombre, edad):   #es un constructor,siempre se le pasa self. (self palabra reservada)
        self.nombre = nombre  #propiedad de self de la clase perro
        self.edad = edad      #propiedad de self de la clase perro

    def habla(self):      #es un metodo, siempre se le pasa self
        print(f"{self.nombre} dice:  Guau guau!")


mi_perro = Perro("Chanchito", 1)

mi_perro.habla()  #llamamos al metodo habla de la clase perro
