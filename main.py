from espacio import Espacio
from apartamento import Apartamento
from casa_rural import CasaRural
from agencia import Agencia
from cliente import Cliente

if __name__ == "__main__":
    
    espacio_apto = Espacio("Salon", 22.5, True)
    espacio_casa = Espacio("Estudio", 18.0, True)

    mi_apartamento = Apartamento("AP1", "Calle random", "chiclana", 100, espacio_apto, 2, True)
    
    mi_casa_rural = CasaRural("CR1", "Campo random 2", "san fernando", 150, espacio_casa, 50, True)

    agencia = Agencia("Agencia Manolito", "agenciainventada@hotmail.com")
    agencia.agregar_alojamiento(mi_apartamento)
    agencia.agregar_alojamiento(mi_casa_rural)

    cliente = Cliente("Pepe", "12345678A", "432432124")
    cliente.reservar(mi_apartamento)
    cliente.mostrar_reserva()

    print("\n--- Cambio de reserva ---")
    cliente.reservar(mi_casa_rural)
    cliente.mostrar_reserva()

    mi_apartamento.cambiar_precio(120)
    mi_casa_rural.aumentar_precio_porcentaje(10) 

    print("\n--- Info Agencia ---")
    agencia.mostrar_info()

    print("\n--- Quitar alojamiento ---")
    agencia.quitar_alojamiento("AP1")
    agencia.mostrar_info()