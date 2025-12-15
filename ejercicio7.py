#7. Registro de estudiantes 
#Crear un programa que permita: 
#• Registrar estudiantes (nombre, edad, promedio) 
#• Guardar cada estudiante como un diccionario 
#• Almacenar todos los estudiantes en una lista 
#Menú de opciones: 
#• agregar estudiante 
#• mostrar estudiantes 
#• mostrar estudiante con mejor promedio 
#• buscar por nombre 
#• eliminar por nombre 
#• salir
def registro_estudiantes():
    estudiantes = []
    while True:
        print("\n--- SISTEMA DE GESTION DE ESTUDIANTES ---")
        print("1. Agregar estudiante")
        print("2. Mostrar todos los estudiantes")
        print("3. Mostrar estudiante con mejor promedio")
        print("4. Buscar estudiante por nombre")
        print("5. Eliminar estudiante por nombre")
        print("6. Salir")
        
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            try:
                nombre = input("Ingrese nombre: ").strip()
                if not nombre:
                    print("Error: El nombre no puede estar vacio.")
                    continue
                    
                edad = int(input("Ingrese edad: "))
                promedio = float(input("Ingrese promedio (0-20): "))
                
                nuevo_estudiante = {
                    "nombre": nombre,
                    "edad": edad,
                    "promedio": promedio
                }
                
                estudiantes.append(nuevo_estudiante)
                print(f"¡Estudiante {nombre} registrado con exito!")
            except ValueError:
                print("Error: Debes ingresar numeros validos para edad y promedio.")

        elif opcion == "2":
            if not estudiantes:
                print("No hay estudiantes registrados.")
            else:
                print("\nListado de Estudiantes:")
                print(f"{'Nombre':<20} | {'Edad':<5} | {'Promedio'}")
                print("-" * 40)
                for est in estudiantes:
                    print(f"{est['nombre']:<20} | {est['edad']:<5} | {est['promedio']:.2f}")

        elif opcion == "3":
            if not estudiantes:
                print("No hay estudiantes registrados para calcular.")
            else:
                mejor = max(estudiantes, key=lambda x: x['promedio'])
                print("\nEstudiante con Mejor Promedio:")
                print(f"Nombre: {mejor['nombre']}")
                print(f"Promedio: {mejor['promedio']:.2f}")

        elif opcion == "4":
            nombre_buscar = input("Ingrese el nombre a buscar: ").strip()
            encontrado = False
            
            for est in estudiantes:
                if est['nombre'].lower() == nombre_buscar.lower():
                    print(f"\n¡Encontrado! -> Nombre: {est['nombre']}, Edad: {est['edad']}, Promedio: {est['promedio']}")
                    encontrado = True
                    break 
            
            if not encontrado:
                print("Estudiante no encontrado.")

        elif opcion == "5":
            nombre_borrar = input("Ingrese el nombre a eliminar: ").strip()
            encontrado = False
            
            for est in estudiantes:
                if est['nombre'].lower() == nombre_borrar.lower():
                    estudiantes.remove(est)
                    print(f"El estudiante {est['nombre']} ha sido eliminado.")
                    encontrado = True
                    break
            
            if not encontrado:
                print("No se encontro ese nombre para eliminar.")
        elif opcion == "6":
            print("Cerrando el sistema")
            break

        else:
            print("Opcion no valida. Intente de nuevo.")

if __name__ == "__main__":
    registro_estudiantes()