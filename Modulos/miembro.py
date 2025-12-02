from Modulos.libro import Libro

class Miembro:
    def __init__(self, nombre , m_id):
        self.nombre = nombre
        self.m_id = m_id
        self.libros_prestados=[]
        
    def __str__ (self):
        libros= ", ".join([libro.titulo for libro in self.libros_prestados]) if self.libros_prestados else "Ninguno"
        
        return f"Nombre: {self.nombre} ID: {self.m_id}) - Libros prestados: {libros}"