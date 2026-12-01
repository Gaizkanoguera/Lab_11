import biblioteca as b

mi_biblioteca = b.Biblioteca()

libro1 = b.Libro("Rayuela", "Julio Cortázar", 1963)
libro2 = b.Libro("Ficciones", "Jorge Luis Borges", 1944)
libro3 = b.Libro("Pedro Páramo", "Juan Rulfo", 1955)

mi_biblioteca.agregar_libro(libro1)
mi_biblioteca.agregar_libro(libro2)
mi_biblioteca.agregar_libro(libro3)

encontrado = mi_biblioteca.buscar_por_titulo("Ficciones")
if encontrado is not None:
    print(encontrado.mostrar_info())

encontrado.prestar()
print(encontrado.mostrar_info())

encontrado.prestar()
print(encontrado.mostrar_info())

encontrado.devolver()
print(encontrado.mostrar_info())

no_existe = mi_biblioteca.buscar_por_titulo("La sombra del viento")
print(no_existe)
