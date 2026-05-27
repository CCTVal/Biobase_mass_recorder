# Mass recorder

## Introducción

Este programa está diseñado para conectar una cámara web apuntando a una balanza BIOBASE con display numérico de siete segmentos, registrando los pesos leídos.

## Funcionamiento

El programa principal es measure.py. Este saca las fotos, las interpreta y las registra en archivos .txt. También genera un log donde va tirando todos los errores, con su respectivo timestamp.

La posición de los segmentos está hardcodeada en callibrate.py. Ejecutar ese programa después de ejecutar el measure un rato generará una imagen llamada "check_pixels_positions" que te permitirá ver a qué parte de la imagen corresponden los pixeles del arreglo. El arreglo está en el orden indicado en la figura:

![](working-with-seven-segment-displays.png)

Además, los dígitos están de derecha a izquierda, es decir: centésimas, décimas, unidades, decenas, centenas.

## Contacto

Cualquier duda, dirigirla a vicente.saona@usm.cl

## Trabajo a futuro

- Hacer una interfaz gráfica donde se puedan clickear los siete segmentos para calibrar sus posiciones.
- Reconocer el punto que separa decimales de unidades para validar que la cámara sigue en la posición correcta con respecto a la balanza.