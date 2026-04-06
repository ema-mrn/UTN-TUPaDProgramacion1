## Caja del Kiosko ## 


## Ejercicio 1 ## 

nombre = input("Cliente: " ).strip() ## Strip evita que queden espacios por delante o atras


while nombre == "" or not nombre.isalpha():
    print("Debe ingresar un nombre valido, el mismo debe contener carateres alfanumericos y no estar vacio")
    nombre = input("Cliente: " ).strip()


## Ejercicio 2 ## 

cantidad_str = input("ingresa la cantidad de productos: ").strip()

while not cantidad_str.isdigit() or int(cantidad_str) == 0:
    print("Debe ingresar un numero valido mayor a 0")
    cantidad_str = input("ingresa la cantidad de productos: ").strip()


cantidad_int = int(cantidad_str)


## Ejercicio 3 y 4 ## 


total_sin_descuento = 0
total_con_descuento = 0.0



for i in range(1,cantidad_int + 1):
    precio_str = input(f"Producto {i} - Precio: ").strip()

    while not precio_str.isdigit() or int(precio_str) <= 0:
        print("Error el precio debe ser un entero positivo")
        precio_str = input(f"Producto {i} - Precio: ").strip()

    precio_int = int(precio_str)



    desc = input("Descuento en S/N: ").strip().lower()

    while desc not in ("s,n"):
        print("Error ingrese S para si o N para no")
        desc = input("Descuento en S/N: ").strip().lower()

    total_sin_descuento += precio_int

    if desc == "s":
        precio_final = precio_int * 0.9
    else: 
        precio_final = precio_int

    total_con_descuento += precio_final


ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad_int


print()
print(f"Total sin descuento: ${total_sin_descuento:.2f} ")
print(f"Total con descuento: ${total_con_descuento:.2f} ")
print(f"Ahorro total: ${ahorro:.2f} ")
print(f"Promedio: ${promedio:.2f} ")



######################################################################################



# Ejercicio 2 - Acceso al Campus y Menú Seguro

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos_maximos = 3
intentos = 0

# Login con máximo 3 intentos
while intentos < intentos_maximos:
    usuario = input("Ingrese usuario: ")
    clave = input("Ingrese clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("\nAcceso correcto. Bienvenido al campus.\n")

        # Menú repetitivo
        while True:
            print("=== MENÚ ===")
            print("1. Ver estado de inscripcion")
            print("2. Cambiar clave")
            print("3. Mostrar mensaje motivacional")
            print("4. Salir")

            opcion = input("Seleccione una opcion (1-4): ")

            # Validación: debe ser número
            if not opcion.isdigit():
                print("Error: debe ingresar un numero.\n")
                continue

            opcion = int(opcion)

            # Validación: debe estar entre 1 y 4
            if opcion < 1 or opcion > 4:
                print("Error: la opcion debe estar entre 1 y 4.\n")
                continue

            if opcion == 1:
                print("Estado de inscripcion: Inscripto\n")

            elif opcion == 2:
                nueva_clave = input("Ingrese nueva clave: ")
                confirmacion = input("Confirme la nueva clave: ")

                if len(nueva_clave) < 6:
                    print("Error: la nueva clave debe tener al menos 6 caracteres.\n")
                elif nueva_clave != confirmacion:
                    print("Error: las claves no coinciden.\n")
                else:
                    clave_correcta = nueva_clave
                    print("Clave cambiada correctamente.\n")

            elif opcion == 3:
                print("Mensaje motivacional: Seguí aprendiendo, vas bien\n")

            elif opcion == 4:
                print("Saliendo del sistema")
                break

        break

    else:
        intentos += 1
        print(f"Usuario o clave incorrectos. Intento {intentos} de {intentos_maximos}.\n")

# Si falla 3 veces
if intentos == intentos_maximos:
    print("Cuenta bloqueada.")



#######################################

## Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

# Turnos 
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

# Nombre del operador
operador = input("Ingrese su nombre: ")
while not operador.isalpha():
    operador = input("Error. Ingrese solo letras: ")

print(f"\nBienvenido {operador}\n")

while True:
    print("=== MENÚ ===")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del dia")
    print("4. Ver resumen general")
    print("5. Salir")

    opcion = input("Seleccione opcion: ")

    if not opcion.isdigit():
        print("Error: debe ser un numero\n")
        continue

    opcion = int(opcion)

    # RESERVAR
    if opcion == 1:
        dia = input("Ingrese día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Dia invalido\n")
            continue

        nombre = input("Ingrese nombre del paciente: ")
        if not nombre.isalpha():
            print("Nombre inválido\n")
            continue

        # LUNES
        if dia == "1":
            if nombre in (lunes1, lunes2, lunes3, lunes4):
                print("Ese nombre ya tiene turno ese dia\n")
            elif lunes1 == "":
                lunes1 = nombre
                print("Turno asignado en Lunes 1\n")
            elif lunes2 == "":
                lunes2 = nombre
                print("Turno asignado en Lunes 2\n")
            elif lunes3 == "":
                lunes3 = nombre
                print("Turno asignado en Lunes 3\n")
            elif lunes4 == "":
                lunes4 = nombre
                print("Turno asignado en Lunes 4\n")
            else:
                print("No hay turnos disponibles el lunes\n")

        # MARTES
        elif dia == "2":
            if nombre in (martes1, martes2, martes3):
                print("Ese nombre ya tiene turno ese dia\n")
            elif martes1 == "":
                martes1 = nombre
                print("Turno asignado en Martes 1\n")
            elif martes2 == "":
                martes2 = nombre
                print("Turno asignado en Martes 2\n")
            elif martes3 == "":
                martes3 = nombre
                print("Turno asignado en Martes 3\n")
            else:
                print("No hay turnos disponibles el martes\n")

    # CANCELAR
    elif opcion == 2:
        dia = input("Ingrese dia (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Dia invalido\n")
            continue

        nombre = input("Ingrese nombre del paciente: ")
        if not nombre.isalpha():
            print("Nombre invalido\n")
            continue

        encontrado = False

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
                encontrado = True
            elif lunes2 == nombre:
                lunes2 = ""
                encontrado = True
            elif lunes3 == nombre:
                lunes3 = ""
                encontrado = True
            elif lunes4 == nombre:
                lunes4 = ""
                encontrado = True

        elif dia == "2":
            if martes1 == nombre:
                martes1 = ""
                encontrado = True
            elif martes2 == nombre:
                martes2 = ""
                encontrado = True
            elif martes3 == nombre:
                martes3 = ""
                encontrado = True

        if encontrado:
            print("Turno cancelado\n")
        else:
            print("No se encontró ese turno\n")

    #  VER AGENDA 
    elif opcion == 3:
        dia = input("Ingrese día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("\n--- Lunes ---")
            print("Turno 1:", lunes1 if lunes1 != "" else "libre")
            print("Turno 2:", lunes2 if lunes2 != "" else "libre")
            print("Turno 3:", lunes3 if lunes3 != "" else "libre")
            print("Turno 4:", lunes4 if lunes4 != "" else "libre")
            print()

        elif dia == "2":
            print("\n--- Martes ---")
            print("Turno 1:", martes1 if martes1 != "" else "libre")
            print("Turno 2:", martes2 if martes2 != "" else "libre")
            print("Turno 3:", martes3 if martes3 != "" else "libre")
            print()

        else:
            print("Día inválido\n")

    # RESUMEN 
    elif opcion == 4:
        ocupados_lunes = sum([lunes1 != "", lunes2 != "", lunes3 != "", lunes4 != ""])
        ocupados_martes = sum([martes1 != "", martes2 != "", martes3 != ""])

        libres_lunes = 4 - ocupados_lunes
        libres_martes = 3 - ocupados_martes

        print("\n--- RESUMEN ---")
        print(f"Lunes: {ocupados_lunes} ocupados / {libres_lunes} libres")
        print(f"Martes: {ocupados_martes} ocupados / {libres_martes} libres")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes\n")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes\n")
        else:
            print("Empate de turnos\n")

    #  SALIR 
    elif opcion == 5:
        print("Saliendo del sistema")
        break

    else:
        print("Opción inválida\n")



##################################################################################


## Ejercicio 4 — “Escape Room: La Bóveda”

# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

# Para regla anti-spam
forzar_seguidas = 0

# Nombre del agente
nombre = input("Ingrese nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Error, solo letras. Ingrese nombre: ")

print("\nBienvenido", nombre)

# Juego principal
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    # Bloqueo por alarma
    if alarma and tiempo <= 3:
        print("\nEl sistema se bloqueó por la alarma. Perdiste.")
        break

    print("\n--- ESTADO ---")
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", "ON" if alarma else "OFF")

    print("\n1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")
    
    opcion = input("Elegir opción: ")

    if not opcion.isdigit():
        print("Opción inválida")
        continue

    opcion = int(opcion)

    #  FORZAR 
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1

        # regla anti-spam
        if forzar_seguidas == 3:
            print("La cerradura se trabó. Se activó la alarma.")
            alarma = True

        else:
            if energia < 40:
                num = input("Riesgo de alarma. Elegir número 1-3: ")
                while not num.isdigit() or int(num) not in [1, 2, 3]:
                    num = input("Ingrese número válido (1-3): ")

                if num == "3":
                    print("Se activó la alarma!")
                    alarma = True
                else:
                    cerraduras_abiertas += 1
                    print("Cerradura abierta")

            else:
                cerraduras_abiertas += 1
                print("Cerradura abierta")

    # HACKEAR 
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        forzar_seguidas = 0  # corta racha

        for i in range(4):
            codigo_parcial += "A"
            print("Hackeo en progreso:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Se abrió una cerradura automáticamente")

    #  DESCANSAR 
    elif opcion == 3:
        tiempo -= 1
        energia += 15

        if energia > 100:
            energia = 100

        if alarma:
            energia -= 10
            print("La alarma consume energía extra")

        forzar_seguidas = 0  # corta racha

    else:
        print("Opción incorrecta")

#  RESULTADO 
if cerraduras_abiertas == 3:
    print("\nGanaste, abriste la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("\nTe quedaste sin energía o tiempo.")



#####################################################


## Ejercicio 5 — “Escape Room:"La Arena del Gladiador"


# Paso 1: pedir nombre
nombre = input("Ingrese el nombre del gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras")
    nombre = input("Ingrese el nombre del gladiador: ")

# Paso 2: variables iniciales
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
turno_gladiador = True

# Paso 3: ciclo de combate
while vida_jugador > 0 and vida_enemigo > 0:

    if turno_gladiador:
        print("\n----------------------------")
        print("Turno de", nombre)
        print("Vida jugador:", vida_jugador)
        print("Vida enemigo:", vida_enemigo)
        print("Pociones:", pociones)
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Elegí una opción: ")

        while not opcion.isdigit():
            print("Error: Debe ingresar un número")
            opcion = input("Elegí una opción: ")

        while opcion != "1" and opcion != "2" and opcion != "3":
            print("Error: Opción inválida")
            opcion = input("Elegí una opción: ")

        # Opción 1: ataque pesado
        if opcion == "1":
            daño_final = danio_pesado

            if vida_enemigo < 20:
                daño_final = danio_pesado * 1.5
                print("Golpe crítico!")

            vida_enemigo = vida_enemigo - daño_final
            print("Atacaste al enemigo por", daño_final, "puntos de daño")

        # Opción 2: ráfaga veloz
        elif opcion == "2":
            print("Usaste Ráfaga Veloz")
            for i in range(3):
                vida_enemigo = vida_enemigo - 5
                print("Golpe conectado por 5 de daño")

        # Opción 3: curar
        elif opcion == "3":
            if pociones > 0:
                vida_jugador = vida_jugador + 30
                pociones = pociones - 1
                print("Curaste 30 puntos de vida")
            else:
                print("No quedan pociones")

        # si el enemigo sigue vivo, ataca
        if vida_enemigo > 0:
            vida_jugador = vida_jugador - danio_enemigo
            print("El enemigo ataco por 12 puntos de daño")

        turno_gladiador = False

    else:
        turno_gladiador = True

# Paso 4: fin del juego
print("\n----------------------------")
if vida_jugador > 0:
    print("VICTORIA", nombre, "ganaste la batalla.")
else:
    print("DERROTA. perdiste el combate.")