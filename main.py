
from funciones import (
    registrar_hogares,
    validar_hogar,
    calcular_puntaje,
    clasificar_prioridad,
    registrar_entregas,
    generar_resumen
)

hogares = registrar_hogares()

for hogar in hogares:

    print("\n----------------------------------------")

    print("Responsable:", hogar["responsable"])
    print("Documento:", hogar["documento"])

    if validar_hogar(hogar):

        puntaje = calcular_puntaje(hogar)

        prioridad = clasificar_prioridad(puntaje)

        print("Estado: Hogar valido")
        print("Puntaje:", puntaje)
        print("Prioridad:", prioridad)

    else:

        print("Estado: Hogar NO valido")
        print("No puede ser priorizado.")


hogares = registrar_entregas(hogares)

generar_resumen(hogares)

print("\nPrograma finalizado.")