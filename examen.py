# examen Sebastian vargas
peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]
}

cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3],
}

def leer_opcion():
    try:
        opcion = int(input("Ingrese una opción: "))
        if 1 <= opcion <= 6:
            return opcion
        else:
            return None
    except ValueError:
        return None


def cupos_genero(genero):
    total_cupos = 0
    genero_buscado = genero.strip().lower()
    
    for codigo, datos in peliculas.items():
        if datos[1].lower() == genero_buscado:
            if codigo in cartelera:
                total_cupos += cartelera[codigo][1]
                
    print(f"Total de cupos disponibles para el género '{genero}': {total_cupos}")


def busqueda_precio(p_min, p_max):
    resultados = []
    
    for codigo, datos_cartelera in cartelera.items():
        precio = datos_cartelera[0]
        cupos = datos_cartelera[1]
        
        if p_min <= precio <= p_max and cupos > 0:
            if codigo in peliculas:
                titulo = peliculas[codigo][0]
                resultados.append(f"{titulo}--{codigo}")
                
    if len(resultados) > 0:
        resultados.sort()  
        print("\nPelículas encontradas:")
        for item in resultados:
            print(item)
    else:
        print("No hay películas en ese rango de precios.")


def buscar_codigo(codigo):
   
    cod_upper = codigo.strip().upper()
    return cod_upper in cartelera

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        cod_upper = codigo.strip().upper()
        cartelera[cod_upper][0] = nuevo_precio
        return True
    return False


def validar_codigo(codigo):
    cod_clean = codigo.strip().upper()
    if cod_clean == "" or cod_clean in peliculas:
        return False
    return True

def validar_titulo(titulo):
    return titulo.strip() != ""

def validar_genero(genero):
    return genero.strip() != ""

def validar_duracion(duracion):
    return duracion > 0

def validar_clasificacion(clasificacion):
    return clasificacion.strip().upper() in ['A', 'B', 'C']

def validar_idioma(idioma):
    return idioma.strip() != ""

def validar_es_3d(es_3d):
    return es_3d.strip().lower() in ['s', 'n']

def validar_precio(precio):
    return precio > 0

def validar_cupos(cupos):
    return cupos >= 0

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    cod_upper = codigo.strip().upper()
    if cod_upper in peliculas:
        return False
    
    
    bool_3d = True if es_3d.strip().lower() == 's' else False
    

    peliculas[cod_upper] = [titulo.strip(), genero.strip().lower(), duracion, clasificacion.strip().upper(), idioma.strip(), bool_3d]
    cartelera[cod_upper] = [precio, cupos]
    return True


def eliminar_pelicula(codigo):
    cod_upper = codigo.strip().upper()
    if cod_upper in peliculas and cod_upper in cartelera:
        del peliculas[cod_upper]
        del cartelera[cod_upper]
        return True
    return False


def menu_principal():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por género")
        print("2. Búsqueda de películas por rango de precio")
        print("3. Actualizar precio de película")
        print("4. Agregar película")
        print("5. Eliminar película")
        print("6. Salir")
        print("=====================================")
        
        opcion = leer_opcion()
        
        if opcion is None:
            print("Debe seleccionar una opción válida")
            continue
            
        if opcion == 1:
            genero = input("Ingrese el género a buscar: ")
            cupos_genero(genero)
            
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese el precio mínimo: "))
                    p_max = int(input("Ingrese el precio máximo: "))
                    
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        busqueda_precio(p_min, p_max)
                        break
                    else:
                        print("Los precios deben ser mayores o iguales a cero y el mínimo menor o igual al máximo.")
                except ValueError:
                    print("Debe ingresar valores enteros")
                    
        elif opcion == 3:
            while True:
                codigo = input("Ingrese el código de la película: ")
                try:
                    nuevo_precio = int(input("Ingrese el nuevo precio: "))
                    if nuevo_precio > 0:
                        if actualizar_precio(codigo, nuevo_precio):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser un entero positivo.")
                        return
                except ValueError:
                    print("El precio debe ser un número entero.")
                
                resp = input("\n¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp != 's':
                    break
                    
        elif opcion == 4:
            print("\n--- Formulario Nueva Película ---")
            codigo = input("Código: ")
            titulo = input("Título: ")
            genero = input("Género: ")
            
            try:
                duracion = int(input("Duración (minutos): "))
            except ValueError:
                duracion = -1
                
            clasificacion = input("Clasificación (A/B/C): ")
            idioma = input("Idioma: ")
            es_3d = input("¿Es 3D? (s/n): ")
            
            try:
                precio = int(input("Precio: "))
            except ValueError:
                precio = -1
                
            try:
                cupos = int(input("Cupos: "))
            except ValueError:
                cupos = -1

            todo_valido = True
            
            if not validar_codigo(codigo):
                print("Error: Código vacío o ya existente en los diccionarios.")
                todo_valido = False
            if not validar_titulo(titulo):
                print("Error: El título no debe estar vacío.")
                todo_valido = False
            if not validar_genero(genero):
                print("Error: El género no debe estar vacío.")
                todo_valido = False
            if not validar_duracion(duracion):
                print("Error: La duración debe ser un número entero mayor que cero.")
                todo_valido = False
            if not validar_clasificacion(clasificacion):
                print("Error: La clasificación debe ser exactamente 'A', 'B' o 'C'.")
                todo_valido = False
            if not validar_idioma(idioma):
                print("Error: El idioma no debe estar vacío.")
                todo_valido = False
            if not validar_es_3d(es_3d):
                print("Error: En 3D debe ingresar exactamente 's' o 'n'.")
                todo_valido = False
            if not validar_precio(precio):
                print("Error: El precio debe ser un entero mayor que cero.")
                todo_valido = False
            if not validar_cupos(cupos):
                print("Error: Los cupos deben ser un entero mayor o igual a cero.")
                todo_valido = False

            if todo_valido:
                if agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
                    print("Película agregada")
                else:
                    print("El código ya existe")
            else:
                print("No se pudo registrar la película debido a errores de validación.")

        elif opcion == 5:
            codigo = input("Ingrese el código de la película a eliminar: ")
            if eliminar_pelicula(codigo):
                print("Película eliminada")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Saliendo del programa...")
            break

menu_principal()