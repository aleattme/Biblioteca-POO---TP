from Modulos.biblioteca import Biblioteca
from Modulos.libro import Libro
from Modulos.miembro import Miembro

def menu_principal():
    print("\n"+"-"*50)
    print("\n               Biblioteca")
    print("\n"+"-"*50)
    print("1.Agregar Libro") 
    print("2.Agregar Miembro")
    print("3.Prestar Libro")
    print("4.Devolver Libro")
    print("5.Mostrar Libros")
    print("6.Mostrar Miembros")
    print("7.Salir")

m_b=Biblioteca()
def main():
    while  True:
        menu_principal()
        opcion=input("Elija una opcion: ")
        if opcion == "1":
            m_b.agregar_libro()
        elif opcion == "2":
            m_b.agregar_miembro()
        elif opcion == "3":
            m_b.prestar_libro()
        elif opcion == "4":
            m_b.devolver_libro ()
        elif opcion == "5":
            m_b.mostrar_libros ()
        elif opcion == "6":
            m_b.mostrar_miembros()
        elif opcion == "7":  
            print("Salida Exitosa")
            break
        else:
            print("Opcion Invalida")

if __name__=="__main__":
    main()

