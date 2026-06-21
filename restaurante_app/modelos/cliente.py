class Cliente:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    def mostrar_informacion(self):
        return f"{self.nombre} - Teléfono: {self.telefono}"

    def __str__(self):
        return self.mostrar_informacion()