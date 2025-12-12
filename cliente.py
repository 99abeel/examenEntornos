class Cliente:
    def __init__(self, nombre, dni, telefono):
        self.nombre = nombre
        self.dni = dni
        self.telefono = telefono
        self.alojamiento_actual = None 

    def mostrar_info(self):
        print(f"Cliente: {self.nombre}, DNI: {self.dni}, Tlf: {self.telefono}")

    def reservar(self, alojamiento):
        self.alojamiento_actual = alojamiento
        print(f"Cliente {self.nombre} ha reservado {alojamiento.codigo}")

    def cancelar_reserva(self):
        self.alojamiento_actual = None
        print("Reserva cancelada.")

    def mostrar_reserva(self):
        if self.alojamiento_actual != None:
            print("--- Reserva del cliente ---")
            self.alojamiento_actual.mostrar_info()
        else:
            print("Este cliente no tiene reserva.")