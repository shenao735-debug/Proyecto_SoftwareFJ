import logging
from abc import ABC, abstractmethod

# 1. MANEJO DE LOGS (Requisito: Registro de eventos y errores) [cite: 18, 31]
logging.basicConfig(
    filename='registro_eventos.log', 
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 2. EXCEPCIÓN PERSONALIZADA [cite: 17]
class ErrorSoftwareFJ(Exception):
    """Clase para manejar errores específicos del sistema"""
    pass

# 3. CLASE ABSTRACTA GENERAL [cite: 21]
class EntidadBase(ABC):
    def __init__(self):
        super().__init__()

# 4. CLASE CLIENTE (Con encapsulación y validación) [cite: 22]
class Cliente(EntidadBase):
    def __init__(self, nombre, id_cliente):
        if not nombre or not id_cliente:
            raise ErrorSoftwareFJ("Nombre o ID de cliente no pueden estar vacíos.")
        self.__nombre = nombre  # Encapsulación (Privado)
        self.__id_cliente = id_cliente

    @property
    def nombre(self):
        return self.__nombre

# 5. CLASE ABSTRACTA SERVICIO [cite: 23]
class Servicio(ABC):
    @abstractmethod
    def calcular_costo(self, cantidad, extra=None):
        pass

    @abstractmethod
    def obtener_descripcion(self):
        pass

# 6. TRES SERVICIOS ESPECIALIZADOS (Herencia y Polimorfismo) [cite: 23, 24]
class ReservaSala(Servicio):
    def calcular_costo(self, horas, limpieza=False):
        # Método con parámetro opcional (Sobrecarga simulada) [cite: 26]
        costo = horas * 45000
        return costo + 10000 if limpieza else costo

    def obtener_descripcion(self):
        return "Reserva de Sala de Juntas"

class AlquilerEquipos(Servicio):
    def calcular_costo(self, unidades, seguro=True):
        costo = unidades * 25000
        return costo + (costo * 0.10) if seguro else costo

    def obtener_descripcion(self):
        return "Alquiler de Proyectores/Laptops"

class Asesoria(Servicio):
    def calcular_costo(self, sesiones, es_festivo=False):
        costo = sesiones * 90000
        return costo * 1.20 if es_festivo else costo

    def obtener_descripcion(self):
        return "Asesoría Técnica Especializada"

# 7. CLASE RESERVA (Manejo avanzado de excepciones) [cite: 25]
class Reserva:
    def __init__(self, cliente, servicio, cantidad, parametro_extra=False):
        try:
            if cantidad <= 0:
                raise ErrorSoftwareFJ("La cantidad/duración debe ser mayor a cero.")
            
            self.cliente = cliente
            self.servicio = servicio
            self.cantidad = cantidad
            self.costo_total = servicio.calcular_costo(cantidad, parametro_extra)
            
            logging.info(f"ÉXITO: Reserva para {cliente.nombre} - {servicio.obtener_descripcion()}")
            print(f"Reserva confirmada para {cliente.nombre}. Total: ${self.costo_total}")
            
        except ErrorSoftwareFJ as e:
            logging.error(f"FALLO EN RESERVA: {e}")
            print(f"Error al crear reserva: {e}")
        except Exception as e:
            logging.error(f"ERROR INESPERADO: {e}")
            print("Ocurrió un error grave, pero el sistema sigue funcionando.")
        finally:
            # Uso de bloque finally para asegurar el cierre de procesos [cite: 17]
            pass

# 8. SIMULACIÓN DE 10 OPERACIONES (Válidas e inválidas) [cite: 32]
def iniciar_sistema():
    print("--- INICIANDO SOFTWARE FJ ---")
    servicios_disponibles = [ReservaSala(), AlquilerEquipos(), Asesoria()]
    
    # Datos de prueba (mezclando registros correctos e incorrectos)
    pruebas = [
        ("Juan Perez", 1, 5, False),    # Válido
        ("", 2, 3, True),               # Inválido (Nombre vacío)
        ("Ana Lopez", 3, -1, False),    # Inválido (Cantidad negativa)
        ("Carlos Ruiz", 4, 2, True),    # Válido
        ("Empresa X", 5, 10, False),    # Válido
        ("Santi H.", 6, 4, True),       # Válido
        ("Error Test", 7, 0, False),    # Inválido (Cantidad cero)
        ("Marta G.", 8, 8, True),       # Válido
        ("Pedro S.", 9, 1, False),      # Válido
        ("Grupo 10", 10, 2, True)       # Válido
    ]

    for nombre, id_c, cant, extra in pruebas:
        try:
            cliente = Cliente(nombre, id_c)
            # Selecciona un servicio de forma rotativa para la prueba
            servicio_actual = servicios_disponibles[id_c % 3]
            Reserva(cliente, servicio_actual, cant, extra)
        except Exception as e:
            logging.warning(f"Operación saltada por error inicial: {e}")
            print(f"Simulación detectó error: {e}")

if __name__ == "__main__":
    iniciar_sistema()
