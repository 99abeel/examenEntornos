class Alojamiento:
    def __init__(self, codigo, direccion, ciudad, precio, espacio):
        self.codigo = codigo
        self.direccion = direccion
        self.ciudad = ciudad
        self.precio_por_noche = precio
        self.espacio_principal = espacio 

    def mostrar_info(self):
        print(f"Alojamiento: {self.codigo}")
        print(f"Direccion: {self.direccion}, {self.ciudad}")
        print(f"Precio: {self.precio_por_noche} euros")
        self.espacio_principal.mostrar_info()

    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.precio_por_noche = nuevo_precio

    def aumentar_precio_porcentaje(self, porcentaje):
        if porcentaje >= 0:
            subida = self.precio_por_noche * (porcentaje / 100)
            self.precio_por_noche = self.precio_por_noche + subida

    def get_precio(self):
        return self.precio_por_noche