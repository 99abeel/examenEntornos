class Agencia:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo_contacto = correo
        self.lista_alojamientos = [] 

    def agregar_alojamiento(self, alojamiento):
        self.lista_alojamientos.append(alojamiento)

    def quitar_alojamiento(self, codigo):
        
        encontrado = None
        for a in self.lista_alojamientos:
            if a.codigo == codigo:
                encontrado = a
                break 
        
        if encontrado != None:
            self.lista_alojamientos.remove(encontrado)
            print(f"Alojamiento {codigo} eliminado.")
        else:
            print("No se ha encontrado el alojamiento.")

    def mostrar_info(self):
        print(f"Agencia: {self.nombre} ({self.correo_contacto})")
        print("Alojamientos disponibles:")
        for a in self.lista_alojamientos:
            a.mostrar_info()
            print("----------------")

    def contar_alojamientos(self):
        return len(self.lista_alojamientos)