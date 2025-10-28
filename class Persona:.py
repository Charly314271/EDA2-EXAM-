class Persona:
    def __init__(self, nombre, edad, espacio):
        """Constructor para inicializar atributos"""
        self.nombre = nombre
        self.edad = edad
        self.espacio = espacio  # Se cambia "space" a "espacio" (evita usar nombres en inglés y español mezclados)

    def saludar(self):
        """Método para saludar"""
        print(f"Hola, me llamo {self.nombre} y tengo {self.edad} años.")

    def cumplir_años(self):
        """Aumenta la edad en 1 año"""
        self.edad += 1
        print(f"¡Feliz cumpleaños, {self.nombre}! Ahora tienes {self.edad} años.")

    def cambiar_nombre(self, nuevo_nombre):
        """Cambia el nombre de la persona"""
        self.nombre = nuevo_nombre
        print(f"Ahora me llamo {self.nombre}.")

# Crear una instancia de Persona
persona1 = Persona("Carlos", 30, "Madrid")

# Llamar a los métodos
persona1.saludar()
persona1.cumplir_años()
persona1.cambiar_nombre("Luis")
persona1.saludar()


class Space(Persona): 
    def __init__(self, nombre, edad, espacio, lugar):
        """Constructor que hereda de Persona y agrega el atributo lugar"""
        super().__init__(nombre, edad, espacio)  # Llama al constructor de Persona
        self.lugar = lugar  # Nuevo atributo

    def mostrar_ubicacion(self):
        """Método que muestra la ubicación"""
        print(f"Me llamo {self.nombre}, tengo {self.edad} años y me encuentro en {self.lugar}.")

# Crear instancia de Space
persona2 = Space("Ana", 25, "Barcelona", "Plaza Cataluña")
persona2.saludar()  # Método heredado de Persona
persona2.mostrar_ubicacion()  # Método propio de Space
#Hacer ejrcicio en


        




        

   