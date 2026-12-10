# Notas de verificación de resultados

Al ejecutar las rutinas del repositorio se detectaron pequeñas diferencias entre algunos resultados impresos en el documento base y los valores que producen directamente las fórmulas implementadas. Para evitar publicar resultados que no coincidan con el código, este repositorio muestra el resultado calculado al ejecutar cada script.

- **Simpson 3/8, ejercicio 3 del subtema 5.3:** para `f(x)=x·e^x`, intervalo `[0,1.5]` y `n=3`, la fórmula estándar de Simpson 3/8 implementada produce aproximadamente **3.2532**. El documento base indica 3.2422; conviene revisar ese resultado antes de entregarlo como valor reproducible.
- **Diferencia hacia adelante O(h²), ejercicio 2 del subtema 5.5:** con `f(x)=sin(x)`, `x=0` y `h=0.1`, la fórmula estándar de tres puntos implementada produce aproximadamente **1.0033**. El documento base indica 0.9967; el código del repositorio permite comprobar el valor de acuerdo con la fórmula escrita.

Estas observaciones no cambian el propósito de los ejercicios: muestran por qué es importante ejecutar y verificar el código, además de revisar las operaciones y los resultados reportados.
