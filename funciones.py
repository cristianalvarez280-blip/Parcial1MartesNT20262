def registrar_hogares():

    hogares = []

    
    print("REGISTRO DE HOGARES")
    

    for contador in range(1, 13):

        print("HOGAR NUMERO", contador)
       

        for intento in range(100):

            documento = input("Documento del responsable: ")

            if documento.isdigit():
                break

            print("ERROR: El documento debe contener solamente numeros.")

        for intento in range(100):

            responsable = input("Nombre completo del responsable: ")

            if responsable != "" and responsable.replace(" ", "").isalpha():
                break

            print("ERROR: El nombre debe contener solamente letras.")    
       
        for intento in range(100):

            barrio = input("Barrio de residencia: ")

            if barrio != "" and barrio.replace(" ", "").isalpha():
                break

            print("ERROR: El barrio debe contener solamente letras.")

        for intento in range(100):

            integrantes = input("Cantidad de integrantes: ")

            if integrantes.isdigit():
                integrantes = int(integrantes)
                break

            print("ERROR: Debe ingresar solamente numeros.")

        for intento in range(100):

            menores = input("Cantidad de menores de edad: ")

            if menores.isdigit():
                menores = int(menores)
                break

            print("ERROR: Debe ingresar solamente numeros.")

        for intento in range(100):

            adultos_mayores = input("Cantidad de adultos mayores: ")

            if adultos_mayores.isdigit():
                adultos_mayores = int(adultos_mayores)
                break

            print("ERROR: Debe ingresar solamente numeros.")

        for intento in range(100):

            ingreso_mensual = input("Ingreso mensual estimado: ")

            if ingreso_mensual.isdigit():
                ingreso_mensual = int(ingreso_mensual)
                break

            print("ERROR: Debe ingresar solamente numeros.")

        hogar = {
            "documento": documento,
            "responsable": responsable,
            "barrio": barrio,
            "integrantes": integrantes,
            "menores": menores,
            "adultos_mayores": adultos_mayores,
            "ingreso_mensual": ingreso_mensual,
            "entregado": False
        }

        hogares.append(hogar)

        print("\nHogar registrado correctamente.")

    return hogares

def validar_hogar(hogar):

    if hogar["integrantes"] <= 0:
        return False

    if hogar["menores"] < 0:
        return False

    if hogar["adultos_mayores"] < 0:
        return False

    if hogar["menores"] + hogar["adultos_mayores"] > hogar["integrantes"]:
        return False

    if hogar["ingreso_mensual"] < 0:
        return False

    return True

def calcular_puntaje(hogar):

    puntaje = 0

    if hogar["ingreso_mensual"] < 1000000:

        puntaje = puntaje + 2

    elif hogar["ingreso_mensual"] <= 2000000:

        puntaje = puntaje + 1

    if hogar["menores"] >= 1:

        if hogar["menores"] >= 3:

            puntaje = puntaje + 3

        else:

            puntaje = puntaje + hogar["menores"]

    if hogar["adultos_mayores"] >= 1:

        puntaje = puntaje + 2

    if hogar["integrantes"] >= 5:

        puntaje = puntaje + 1

    return puntaje

def clasificar_prioridad(puntaje):

    if puntaje <= 2:

        return "Baja"

    elif puntaje <= 4:

        return "Media"

    elif puntaje <= 6:

        return "Alta"

    else:

        return "Urgente"

def registrar_entregas(hogares):

    print("REGISTRO DE ENTREGAS")
    
    for hogar in hogares:

        print("\n----------------------------------------")
        print("Documento:", hogar["documento"])
        print("Responsable:", hogar["responsable"])
        print("Barrio:", hogar["barrio"])

        if validar_hogar(hogar):

            if hogar["entregado"] == False:
              
                for intento in range(100):

                    respuesta = input(
                        "¿Se entrego el paquete? (S/N): "
                    )

                    if respuesta == "S" or respuesta == "s" or respuesta == "N" or respuesta == "n":
                        break

                    print("ERROR: Debe ingresar solamente S o N.")

                if respuesta == "S" or respuesta == "s":

                    hogar["entregado"] = True

                    print("Entrega registrada correctamente.")

                else:

                    print("El hogar queda pendiente.")

            else:

                print("Este hogar ya tiene registrada la entrega.")

        else:

            print("Este hogar NO es valido.")
            print("No se puede registrar la entrega.")

    return hogares

def generar_resumen(hogares):

    total_validos = 0

    prioridad_baja = 0
    prioridad_media = 0
    prioridad_alta = 0
    prioridad_urgente = 0

    paquetes_entregados = 0
    paquetes_pendientes = 0

    for hogar in hogares:

        if validar_hogar(hogar):

            total_validos = total_validos + 1

            puntaje = calcular_puntaje(hogar)

            prioridad = clasificar_prioridad(puntaje)

            if prioridad == "Baja":

                prioridad_baja = prioridad_baja + 1
            elif prioridad == "Media":

               prioridad_media = prioridad_media + 1
            elif prioridad == "Alta":

                prioridad_alta = prioridad_alta + 1
            else:

                prioridad_urgente = prioridad_urgente + 1
            if hogar["entregado"] == True:

                paquetes_entregados = paquetes_entregados + 1
            else:

                paquetes_pendientes = paquetes_pendientes + 1

    
    print("RESUMEN DEL PROGRAMA")

 
    print("\nTotal de hogares validos:", total_validos)

    print("\n--- HOGARES POR PRIORIDAD ---")

    print("Prioridad Baja:", prioridad_baja)
    print("Prioridad Media:", prioridad_media)
    print("Prioridad Alta:", prioridad_alta)
    print("Prioridad Urgente:", prioridad_urgente)

    print("\n--- ENTREGA DE PAQUETES ---")

    print("Paquetes entregados:", paquetes_entregados)
    print("Paquetes pendientes:", paquetes_pendientes)

    print("\n========================================")
