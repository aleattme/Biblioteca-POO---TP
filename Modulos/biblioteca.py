from Modulos.libro import Libro
from Modulos.miembro import Miembro

class Biblioteca: 
    def __init__ (self): 
        self.miembros=[]
        self.libros=[]
    
    def agregar_libro(self): 
        titulo_l=input("Ingrese el Titulo del libro: ")
        autor_l=input("Ingrese el Autor del libro: ")
        isbn_l=input("Ingrese el ISBN del libro: ")

        self.libros.append(Libro(titulo_l,autor_l,isbn_l))
        print("Libro Agregado Exitosamente")
        
    def agregar_miembro(self): 
        id_m=input("Ingrese el ID del Miembro: ")
        nombre_m=input("Ingrese el nombre del Miembro: ")

        self.miembros.append(Miembro(nombre_m,id_m))
        print("Miembro Agregado Exitosamente")
    
    def prestar_libro(self) :
        isbn_p=input("Ingrese el ISBN del libro: ")
        miembro_id=input("Ingrese el ID del Miembro ")

        libro= next((l for l in self.libros if l.isbn == isbn_p), None)
        miembro = next((u for u in self.miembros if u.m_id == miembro_id), None)
        
        if not libro:
            print("Libro no encontrado")
            return 
        if not miembro:
            print("Miembro no encontrado")
            return
        if not libro.estadoDisponible:
            print("El libro ya esta prestado")
            return
        libro.estadoDisponible=False
        libro.prestado=miembro
        miembro.libros_prestados.append(libro)
        print(F"El Libro  {libro.titulo} fue prestado a: {miembro.nombre}")
    
    
    def devolver_libro(self):
        isbn_d=input("Ingrese el ISBN del libro: ")

        libro = next((k for k in self.libros if k.isbn == isbn_d), None)
       

        if not libro:
            print("Libro no encontrado")
            return
    
        if libro.estadoDisponible:
            print("El libro ya estaba disponible")
            return

        miembro=libro.prestado
    
        miembro.libros_prestados.remove(libro)
        libro.estadoDisponible=True
        libro.prestado=None

        print(f"El libro '{libro.titulo}' fue devuelto por {miembro.nombre}")



    
    def mostrar_libros(self):
        print("\n--- LISTA DE LIBROS ---")
        
        for libro in self.libros:
            estado = "Disponible" if libro.estadoDisponible else f"Prestado a {libro.prestado.nombre}"
            print(f"{libro.titulo} - {libro.autor} - {estado}")
    
    def mostrar_miembros(self):
        for m in self.miembros:
            if m.libros_prestados:
                titulos = [libro.titulo for libro in m.libros_prestados]
                print(f"{m.nombre} (ID {m.m_id}) - Libros: {', '.join(titulos)}")
            else:
                print(f"{m.nombre} (ID {m.m_id}) - Sin libros prestados")

    
    
    
        
    