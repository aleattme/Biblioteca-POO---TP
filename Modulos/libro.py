

class Libro:
    def __init__(self, titulo, autor, isbn ):
        self.titulo= titulo
        self.autor= autor
        self.isbn= isbn
        self.estadoDisponible=True
        self.prestado=None
    
    def __str__(self):
        if self.estadoDisponible :
            estado="disponible"
        else:
            estado=f"Prestado a: {self.prestado.nombre}"

            
    


    
       