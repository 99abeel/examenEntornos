from alojamiento import Alojamiento

class CasaRural(Alojamiento):
    def __init__(self, codigo, direccion, ciudad, precio, espacio, jardin, chimenea):
        super().__init__(codigo, direccion, ciudad, precio, espacio)
        self.metros_jardin = jardin
        self.tiene_chimenea = chimenea

    def mostrar_info(self):
        super().mostrar_info()
        if self.tiene_chimenea:
            chi = "Si"
        else:
            chi = "No"
        print(f"Tipo: Casa Rural. Jardin: {self.metros_jardin} m, Chimenea: {chi}")