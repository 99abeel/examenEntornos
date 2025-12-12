class Espacio:
    def __init__(self, nombre, metros, ventanas):
        self.nombre = nombre
        self.metros_cuadrados = metros
        self.tiene_ventanas = ventanas

    def mostrar_info(self):
        if self.tiene_ventanas:
            ven = "Si"
        else:
            ven = "No"
        print(f"Espacio: {self.nombre}, {self.metros_cuadrados} m2, Ventanas: {ven}")