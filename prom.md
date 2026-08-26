Actúa como un experto en Python y desarrolla un programa para un Banco de Alimentos de Medellín. El programa debe servir para registrar hogares, validar su información, calcular un puntaje de prioridad, clasificar los hogares y registrar la entrega de paquetes de alimentos.

Estoy aprendiendo Python y estoy trabajando con funciones, listas, diccionarios, ciclos for, condicionales y validaciones, por lo que el código debe ser sencillo de entender y apropiado para un estudiante.

Requisitos generales
El programa debe estar desarrollado en Python.
Debe tener exactamente 6 funciones.
Debe utilizar listas y diccionarios.
Debe utilizar ciclos for.
No se deben crear funciones adicionales.
El programa debe estar dividido en dos archivos:
funciones.py
main.py
Archivo funciones.py

Debe contener exactamente estas 6 funciones:

registrar_hogares()
validar_hogar(hogar)
calcular_puntaje(hogar)
clasificar_prioridad(puntaje)
registrar_entregas(hogares)
generar_resumen(hogares)
1. Registrar hogares

La función registrar_hogares() debe registrar exactamente 12 hogares.

Para cada hogar debe solicitar:

Documento del responsable.
Nombre completo del responsable.
Barrio de residencia.
Cantidad de integrantes.
Cantidad de menores de edad.
Cantidad de adultos mayores.
Ingreso mensual estimado.

Cada hogar debe almacenarse como un diccionario con esta estructura:

{
    "documento": documento,
    "responsable": responsable,
    "barrio": barrio,
    "integrantes": integrantes,
    "menores": menores,
    "adultos_mayores": adultos_mayores,
    "ingreso_mensual": ingreso_mensual,
    "entregado": False
}

Todos los hogares deben almacenarse en una lista llamada hogares.

Validaciones de entrada

Cuando se soliciten datos numéricos, solo deben permitirse números.

Los siguientes campos son numéricos:

Documento.
Cantidad de integrantes.
Cantidad de menores.
Cantidad de adultos mayores.
Ingreso mensual.

Si el usuario escribe letras, símbolos o una combinación de letras y números, debe aparecer un mensaje de error y debe volver a solicitar el dato.

Para los campos de texto:

Nombre completo del responsable.
Barrio de residencia.

Solo deben permitirse letras y espacios.

Si el usuario introduce números, símbolos o deja el campo vacío, debe mostrar un mensaje de error y volver a solicitarlo.

Importante sobre integrantes, menores y adultos mayores

Durante el registro se deben solicitar normalmente:

Cantidad de integrantes.
Cantidad de menores.
Cantidad de adultos mayores.

Los valores se deben guardar aunque posteriormente puedan resultar inválidos.

La comprobación de que:

menores + adultos mayores <= integrantes

debe realizarse posteriormente mediante la función validar_hogar().

No se debe crear una función adicional para realizar esta validación.

2. Validar hogar

La función validar_hogar(hogar) debe comprobar:

Que la cantidad de integrantes sea mayor que 0.
Que la cantidad de menores no sea negativa.
Que la cantidad de adultos mayores no sea negativa.
Que la suma de menores y adultos mayores no sea mayor que la cantidad total de integrantes.
Que el ingreso mensual no sea negativo.

Debe retornar:

True

si el hogar es válido y:

False

si el hogar no es válido.

3. Calcular puntaje

La función calcular_puntaje(hogar) debe calcular la prioridad del hogar utilizando estas reglas:

Ingreso mensual
Menor de $1.000.000 → 2 puntos.
Entre $1.000.000 y $2.000.000 → 1 punto.
Mayor de $2.000.000 → 0 puntos.
Menores
Si tiene 1 menor → 1 punto.
Si tiene 2 menores → 2 puntos.
Si tiene 3 o más menores → 3 puntos.
Adultos mayores
Si tiene uno o más adultos mayores → 2 puntos.
Integrantes
Si el hogar tiene 5 o más integrantes → 1 punto.

La función debe retornar el puntaje total.

4. Clasificar prioridad

La función clasificar_prioridad(puntaje) debe clasificar el hogar así:

0 a 2 puntos → "Baja"
3 a 4 puntos → "Media"
5 a 6 puntos → "Alta"
7 puntos o más → "Urgente"

Debe retornar el texto correspondiente.

5. Registrar entregas

La función registrar_entregas(hogares) debe recorrer todos los hogares utilizando un ciclo for.

Debe mostrar:

Documento.
Responsable.
Barrio.

Si el hogar es válido y todavía no tiene registrada la entrega, debe preguntar:

¿Se entrego el paquete? (S/N):

Solo se deben aceptar:

S
s
N
n

Si responde S o s, el campo:

"entregado"

debe cambiar a:

True

Si responde N o n, debe permanecer como:

False

Si el hogar no es válido, debe indicar que no se puede registrar la entrega.

6. Generar resumen

La función generar_resumen(hogares) debe recorrer todos los hogares utilizando un ciclo for.

Debe mostrar:

Total de hogares válidos.
Cantidad de hogares con prioridad Baja.
Cantidad con prioridad Media.
Cantidad con prioridad Alta.
Cantidad con prioridad Urgente.
Cantidad de paquetes entregados.
Cantidad de paquetes pendientes.
Archivo main.py

El archivo main.py debe importar las 6 funciones desde funciones.py.

Debe realizar este proceso:

Mostrar el título del programa.
Registrar los 12 hogares.
Recorrer los hogares y evaluar cada uno.
Mostrar para cada hogar:
Responsable.
Documento.
Estado.
Puntaje si es válido.
Prioridad si es válido.
Registrar las entregas.
Generar el resumen.
Mostrar "Programa finalizado."
Condiciones finales
Exactamente 6 funciones.
Utilizar ciclos for.
Utilizar listas y diccionarios.
No utilizar while.
No crear funciones adicionales.
Validar correctamente números y textos.
Mantener el código sencillo y apropiado para un estudiante que está aprendiendo Python.
Entregar los dos archivos completos y separados:
funciones.py
main.py
El código debe estar listo para copiar y pegar y ejecutar.