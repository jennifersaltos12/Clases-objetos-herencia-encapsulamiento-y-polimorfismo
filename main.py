# Tarea: Aplicación de Conceptos de POO en Python
# Descripción: Ejemplo de un sistema de vehículos

# 1. CLASE BASE (Demuestra Encapsulación)
class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        # Atributo privado (Encapsulamiento - se usa __)
        self.__encendido = False

    def arrancar(self):
        self.__encendido = True
        return f"El {self.marca} {self.modelo} ha arrancado."

    # Método que será usado para el Polimorfismo
    def describir(self):
        return f"Vehículo marca {self.marca}, modelo {self.modelo}."

# 2. CLASE DERIVADA (Demuestra Herencia)
class Moto(Vehiculo):
    def __init__(self, marca, modelo, tipo_casco):
        # Heredamos los atributos de la clase base
        super().__init__(marca, modelo)
        self.tipo_casco = tipo_casco

    # 3. POLIMORFISMO (Sobrescritura de método)
    def describir(self):
        # Cambiamos el comportamiento del método de la clase base
        return f"Moto {self.marca} {self.modelo}. Requiere casco tipo: {self.tipo_casco}."

# --- INSTANCIAS Y PRUEBA DEL PROGRAMA ---

if __name__ == "__main__":
    # Crear instancia de la clase base
    mi_auto = Vehiculo("Toyota", "Corolla")
    print(mi_auto.describir())
    print(mi_auto.arrancar())

    print("-" * 30)

    # Crear instancia de la clase derivada
    mi_moto = Moto("Yamaha", "MT-07", "Integral")
    # Aquí se nota el polimorfismo: el mismo método 'describir' actúa diferente
    print(mi_moto.describir())
    print(mi_moto.arrancar())