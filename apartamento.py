from alojamiento import Alojamiento

class Apartamento(Alojamiento):
    def __init__(self, codigo, direccion, ciudad, precio, espacio, planta, ascensor):
        super().__init__(codigo, direccion, ciudad, precio, espacio)
        self.numero_planta = planta
        self.tiene_ascensor = ascensor

    def mostrar_info(self):
        super().mostrar_info()
        if self.tiene_ascensor:
            asc = "Si"
        else:
            asc = "No"
        print(f"Tipo: Apartamento. Planta: {self.numero_planta}, Ascensor: {asc}")