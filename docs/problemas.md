# Problemas resueltos y casos de validación — Tema 5

Este apartado reúne los ejercicios de los seis subtemas. En cada problema se presenta qué se busca, cómo se aplica el método, cómo interpretar el código y qué significa el resultado. Los tres primeros de cada subtema son ejercicios válidos; los dos últimos son casos intencionalmente incorrectos para comprobar que el programa detecte datos o condiciones que no cumplen los requisitos matemáticos.

> **Importante:** los casos incorrectos no son ejercicios con una respuesta numérica. Su propósito es mostrar por qué debe detenerse el cálculo y qué condición debe corregirse.

---

## 5.1 Fórmulas cerradas de Newton-Cotes

### Problema 1. Integrar una función cúbica con Simpson 3/8

**Planteamiento.** Aproximar la integral de (f(x)=2x^3-3x^2+5) en el intervalo de 0 a 3.

**Procedimiento y explicación.**
1. Se identifica que la función es cúbica y que el intervalo es ([0,3]).
2. La regla cerrada de Simpson 3/8 utiliza cuatro nodos igualmente espaciados: los dos extremos y dos puntos interiores.
3. Se calcula el paso (h=(b-a)/3).
4. Se evalúa la función en los cuatro nodos y se sustituyen los valores en la expresión (3h/8[f(x_0)+3f(x_1)+3f(x_2)+f(x_3)]).

**Código relacionado:** `simpson_38_cerrada(...)` en `src/01_newton_cotes.py`.

**Resultado e interpretación.** El programa imprime la aproximación y la compara con 28.5000. En este caso, Simpson 3/8 integra exactamente una función cúbica en aritmética exacta, porque su grado de precisión incluye polinomios hasta grado tres.

### Problema 2. Aplicar la regla de Boole a una exponencial

**Planteamiento.** Aproximar la integral de (f(x)=e^{-x/2}) entre 0 y 4.

**Procedimiento y explicación.**
1. Se divide el intervalo en cuatro subintervalos iguales, por lo que se necesitan cinco nodos.
2. Se evalúa la exponencial en cada nodo.
3. Se ponderan los valores con los coeficientes 7, 32, 12, 32 y 7.
4. La suma ponderada se multiplica por (2h/45), que es el factor de la regla de Boole.

**Código relacionado:** `boole(...)` en `src/01_newton_cotes.py`.

**Resultado e interpretación.** El código muestra una aproximación cercana a la referencia 1.7293. La regla de Boole utiliza cinco puntos y suele ofrecer una aproximación precisa cuando la función es suficientemente suave en el intervalo.

### Problema 3. Aproximar una integral con Simpson 1/3

**Planteamiento.** Calcular aproximadamente la integral de (f(x)=\sqrt{x+1}) en ([0,3]).

**Procedimiento y explicación.**
1. Simpson 1/3 utiliza tres nodos: inicio, punto medio y final.
2. Se calcula el punto medio del intervalo.
3. Se evalúa la raíz en los tres nodos.
4. Se aplica el promedio ponderado (h/3[f(x_0)+4f(x_1)+f(x_2)]).

**Código relacionado:** `simpson_13(...)` en `src/01_newton_cotes.py`.

**Resultado e interpretación.** El programa imprime la aproximación y la compara con 4.6667. La ponderación da mayor importancia al punto medio, lo que permite representar mejor la curvatura que una aproximación basada únicamente en los extremos.

### Problema 4. Orden de Newton-Cotes no implementado

**Planteamiento.** Se solicita validar el orden (n=8), aunque el programa solo implementa los órdenes 1, 2, 3 y 4.

**¿Por qué es incorrecto?** El orden solicitado no pertenece al conjunto de órdenes admitidos por esta implementación. Continuar como si estuviera soportado podría aplicar una fórmula equivocada.

**Código relacionado:** `newton_cotes_validar_orden(8)`.

**Resultado esperado.** Se genera un `ValueError` con el mensaje de que el orden está fuera del conjunto implementado. Para resolverlo se debe elegir un orden admitido o programar y verificar la fórmula correspondiente.

### Problema 5. Evaluar una función con singularidad en un nodo

**Planteamiento.** Se intenta evaluar (f(x)=1/x) en nodos que incluyen (x=0).

**¿Por qué es incorrecto?** La división entre cero no está definida. Por ello, uno de los valores de la tabla no es finito y no puede utilizarse de forma válida en la fórmula de integración.

**Código relacionado:** evaluación de `1/np.linspace(0,2,3)` y validación con `newton_cotes_validar_nodos(y)`.

**Resultado esperado.** El programa detecta el valor no finito y muestra un error de validación. Se tendría que modificar el intervalo o tratar matemáticamente la singularidad antes de integrar.

---

## 5.2 Regla trapezoidal

### Problema 1. Integrar (e^x) con cuatro trapecios

**Planteamiento.** Aproximar la integral de (e^x) en ([0,2]) usando (n=4) subintervalos.

**Procedimiento y explicación.**
1. Se calcula el ancho de cada subintervalo: (h=(2-0)/4).
2. Se generan cinco nodos desde 0 hasta 2.
3. Se evalúa (e^x) en cada nodo.
4. Se suman los extremos una sola vez y los puntos interiores con doble peso.
5. Se multiplica la suma por (h/2).

**Código relacionado:** `trapecio_compuesto(np.exp,0,2,4)` en `src/02_trapecio.py`.

**Resultado e interpretación.** El programa entrega una aproximación numérica de la integral. Cada par de puntos consecutivos forma un trapecio; la suma de sus áreas aproxima el área bajo la curva.

### Problema 2. Integrar el logaritmo natural

**Planteamiento.** Aproximar la integral de (ln(x)) desde 1 hasta 3 con cuatro subintervalos.

**Procedimiento y explicación.**
1. El intervalo no contiene valores negativos ni cero, por lo que (ln(x)) está definido en todos los nodos.
2. Se divide ([1,3]) en cuatro partes iguales.
3. Se calcula el logaritmo en cada nodo.
4. Se aplica la regla trapezoidal compuesta, sumando las áreas de los trapecios.

**Código relacionado:** `trapecio_compuesto(np.log,1,3,4)`.

**Resultado e interpretación.** La salida es una aproximación del área bajo la curva logarítmica. Al aumentar el número de subintervalos normalmente se obtiene una aproximación más fina, aunque también aumenta el número de evaluaciones.

### Problema 3. Estimar trabajo mecánico a partir de datos experimentales

**Planteamiento.** Se proporcionan posiciones (x=[0,0.5,1,1.5,2]) y fuerzas (F=[0,45,80,95,60]). Se desea aproximar el trabajo realizado.

**Procedimiento y explicación.**
1. El trabajo se obtiene integrando la fuerza respecto al desplazamiento.
2. En lugar de una función continua, se tienen mediciones experimentales de fuerza.
3. Para cada par de mediciones se calcula el área de un trapecio: ancho por el promedio de las dos fuerzas.
4. Se suman las áreas de todos los intervalos.

**Código relacionado:** `trapecio_datos(x,F)`.

**Resultado e interpretación.** El resultado se expresa en joules si la posición está en metros y la fuerza en newtons. Este procedimiento es útil en ingeniería para estimar trabajo a partir de datos medidos durante una prueba.

### Problema 4. Número de subintervalos no entero

**Planteamiento.** Se llama a la función con (n=3.5).

**¿Por qué es incorrecto?** El número de subintervalos debe ser un entero positivo. No es posible construir 3.5 divisiones iguales como requiere el algoritmo.

**Código relacionado:** `trapecio_compuesto(np.exp,0,2,3.5)`.

**Resultado esperado.** Se genera un `ValueError` que indica que (n) debe ser un entero positivo. Se corrige utilizando un valor entero, por ejemplo 3 o 4.

### Problema 5. Datos con paso no uniforme al validar uniformidad

**Planteamiento.** Se revisan los nodos ([0,1,3,6]) con la función que comprueba paso uniforme.

**¿Por qué es incorrecto?** Las separaciones entre nodos son 1, 2 y 3; por lo tanto, no existe un único paso constante. La validación no permite tratarlos como una tabla uniformemente espaciada.

**Código relacionado:** `validar_paso_uniforme([0,1,3,6])`.

**Resultado esperado.** Se muestra un error que indica que los datos no tienen paso uniforme. Para estos datos se pueden sumar trapecios individuales, como hace `trapecio_datos`, en vez de asumir un paso constante.

---

## 5.3 Reglas de Simpson 1/3 y 3/8

### Problema 1. Simpson 1/3 para una función cúbica

**Planteamiento.** Aproximar la integral de (3x^3-x+2) en ([1,3]) con (n=4).

**Procedimiento y explicación.**
1. Se verifica que (n=4) sea entero, par y al menos 2.
2. Se calcula (h=(b-a)/n) y se generan cinco nodos.
3. Se evalúa la función en todos ellos.
4. Los nodos interiores alternan los coeficientes 4 y 2; los extremos tienen coeficiente 1.
5. Se multiplica la suma ponderada por (h/3).

**Código relacionado:** `simpson_13(...,1,3,4)` en `src/03_simpson.py`.

**Resultado e interpretación.** Simpson 1/3 es exacto para polinomios de grado hasta tres en condiciones ideales. Por eso es especialmente adecuado para este ejemplo cúbico.

### Problema 2. Simpson 1/3 para una función no polinómica

**Planteamiento.** Aproximar la integral de (1/\sqrt{1+x^3}) en ([0,2]) con seis subintervalos.

**Procedimiento y explicación.**
1. Se comprueba que seis sea un número par de subintervalos.
2. Se calculan siete nodos igualmente espaciados.
3. Se evalúa la función en cada nodo.
4. Se aplica la suma de Simpson 1/3 con coeficientes alternados 4 y 2.

**Código relacionado:** `simpson_13(...,0,2,6)`.

**Resultado e interpretación.** Como la función no es un polinomio cúbico, el resultado es una aproximación. La precisión depende del comportamiento de la función y del tamaño de paso.

### Problema 3. Simpson 3/8 para (xe^x)

**Planteamiento.** Aproximar la integral de (xe^x) en ([0,1.5]) con tres subintervalos.

**Procedimiento y explicación.**
1. Simpson 3/8 exige que el número de subintervalos sea múltiplo de tres.
2. Con (n=3), se forman cuatro nodos igualmente espaciados.
3. Se evalúa (xe^x) en los cuatro nodos.
4. Los extremos tienen peso 1 y los dos puntos interiores tienen peso 3.
5. Se multiplica por (3h/8).

**Código relacionado:** `simpson_38(...,0,1.5,3)`.

**Resultado e interpretación.** El programa proporciona la aproximación de la integral. La regla 3/8 resulta conveniente cuando el intervalo se divide en grupos de tres subintervalos.

### Problema 4. Simpson 1/3 con cero subintervalos

**Planteamiento.** Se intenta aplicar Simpson 1/3 con (n=0).

**¿Por qué es incorrecto?** El método requiere un número par de subintervalos y como mínimo dos. Con cero no se puede calcular el paso ni construir los nodos necesarios.

**Código relacionado:** `simpson_13(lambda x:x**2,0,1,0)`.

**Resultado esperado.** Se genera un `ValueError` con los requisitos de Simpson 1/3. Se debe elegir un entero par mayor o igual que dos.

### Problema 5. Simpson 3/8 con siete subintervalos

**Planteamiento.** Se intenta aplicar Simpson 3/8 con (n=7).

**¿Por qué es incorrecto?** Siete no es múltiplo de tres, por lo que no se puede aplicar directamente la regla compuesta implementada.

**Código relacionado:** `simpson_38(lambda x:x**2,0,1,7)`.

**Resultado esperado.** Se genera un `ValueError`. Se puede elegir (n=3,6,9,ldots), o combinar reglas de integración si el problema requiere otra partición.

---

## 5.4 Diferenciación numérica

### Problema 1. Derivar (ln(x)) con diferencia centrada

**Planteamiento.** Aproximar la primera derivada de (ln(x)) en (x=2.5), usando (h=0.1).

**Procedimiento y explicación.**
1. Se selecciona la fórmula centrada porque utiliza un punto a cada lado de (x).
2. Se evalúa la función en (x+h=2.6) y (x-h=2.4).
3. Se resta el valor de la izquierda al de la derecha.
4. Se divide entre (2h).

**Código relacionado:** `centrada(np.log,2.5,0.1)` en `src/04_diferenciacion.py`.

**Resultado e interpretación.** La aproximación representa la pendiente local de (ln(x)) cerca de 2.5. La diferencia centrada suele ser más precisa que la fórmula hacia adelante con el mismo paso, debido a la simetría de sus evaluaciones.

### Problema 2. Derivar (e^{-2x}) hacia adelante

**Planteamiento.** Aproximar la derivada de (e^{-2x}) en (x=0.5), con (h=0.05).

**Procedimiento y explicación.**
1. Se utiliza la fórmula hacia adelante, que requiere el valor en (x) y en (x+h).
2. Se evalúa la función en 0.5 y 0.55.
3. Se calcula la diferencia entre ambas evaluaciones.
4. Se divide entre el paso (h).

**Código relacionado:** `adelante(lambda x:np.exp(-2*x),0.5,0.05)`.

**Resultado e interpretación.** El resultado aproxima la pendiente de la función en el punto indicado. La fórmula es útil cuando no se dispone de datos a la izquierda del punto, aunque su error de truncamiento suele ser mayor que el de la diferencia centrada.

### Problema 3. Segunda derivada de (sin(2x))

**Planteamiento.** Aproximar la segunda derivada de (sin(2x)) en (x=0.5), usando (h=0.05).

**Procedimiento y explicación.**
1. Se evalúa la función en (x+h), (x) y (x-h).
2. Se suma el valor de los extremos y se resta dos veces el valor central.
3. Se divide entre (h^2).

**Código relacionado:** `segunda(lambda x:np.sin(2*x),0.5,0.05)`.

**Resultado e interpretación.** La segunda derivada describe la curvatura local de la función. En aplicaciones físicas puede relacionarse con aceleración cuando la variable independiente es el tiempo y la función representa posición.

### Problema 4. Paso de diferenciación igual a cero

**Planteamiento.** Se solicita calcular la segunda derivada usando (h=0).

**¿Por qué es incorrecto?** Las fórmulas de diferencias finitas dividen entre (h) o (h^2). Si el paso vale cero, se produce una división no válida y no existe separación entre los puntos de evaluación.

**Código relacionado:** `segunda(lambda x:np.sin(2*x),0.5,0)`.

**Resultado esperado.** Se genera un `ValueError` que indica que (h) debe ser positivo. Se debe seleccionar un paso mayor que cero.

### Problema 5. Evaluación fuera del dominio de (ln(x))

**Planteamiento.** Se intenta aproximar la derivada centrada de (ln(x)) en (x=0.05), con (h=0.1).

**¿Por qué es incorrecto?** La fórmula centrada necesita evaluar (x-h=-0.05), pero el logaritmo natural no está definido en los números reales negativos. El punto de evaluación queda fuera del dominio real de la función.

**Código relacionado:** `centrada_log(0.05,0.1)`.

**Resultado esperado.** Se genera un `ValueError` antes de evaluar el logaritmo. Se puede reducir (h) o elegir un punto (x) que permita que ambos nodos estén dentro del dominio.

---

## 5.5 Fórmulas de diferenciación de alta precisión

### Problema 1. Diferencia centrada de orden cuatro para (e^{x/2})

**Planteamiento.** Aproximar la derivada de (e^{x/2}) en (x=1), con (h=0.1), usando la fórmula centrada de orden cuatro.

**Procedimiento y explicación.**
1. La fórmula requiere cuatro evaluaciones: (x-2h), (x-h), (x+h) y (x+2h).
2. Se combinan los valores con coeficientes (1,-8,8,-1), respetando los signos de la fórmula programada.
3. La suma se divide entre (12h).

**Código relacionado:** `centrada_o4(...,1,0.1)` en `src/05_high_accuracy.py`.

**Resultado e interpretación.** La fórmula tiene un error de truncamiento del orden de (h^4), por lo que puede proporcionar mayor precisión que la diferencia centrada básica cuando la función es suficientemente suave y el paso está bien elegido.

### Problema 2. Diferencia hacia adelante de orden dos para (sin(x))

**Planteamiento.** Aproximar la derivada de (sin(x)) en cero con (h=0.1).

**Procedimiento y explicación.**
1. Se usa el valor actual y dos puntos hacia adelante.
2. Se evalúa la función en (x), (x+h) y (x+2h).
3. Se combinan los resultados como ([-3f(x)+4f(x+h)-f(x+2h)]/(2h)).

**Código relacionado:** `adelante_o2(np.sin,0,0.1)`.

**Resultado e interpretación.** Esta expresión mejora la aproximación hacia adelante básica porque cancela términos de error de menor orden. Es útil cuando no se tienen datos antes del punto de interés.

### Problema 3. Diferencia hacia atrás de orden dos para (x^3)

**Planteamiento.** Aproximar la derivada de (x^3) en (x=2), con (h=0.1), usando una fórmula hacia atrás.

**Procedimiento y explicación.**
1. Se utilizan los puntos (x), (x-h) y (x-2h).
2. Se evalúa la función en los tres puntos.
3. Se sustituyen los valores en ([3f(x)-4f(x-h)+f(x-2h)]/(2h)).

**Código relacionado:** `atras_o2(lambda x:x**3,2,0.1)`.

**Resultado e interpretación.** La fórmula aproxima la pendiente usando únicamente el punto actual y puntos anteriores. Puede ser conveniente al trabajar cerca del extremo final de una tabla de mediciones.

### Problema 4. Cantidad insuficiente de nodos

**Planteamiento.** Se intenta aplicar la fórmula hacia adelante de orden dos con solo dos datos.

**¿Por qué es incorrecto?** La expresión necesita tres nodos: el actual y dos puntos posteriores. Con dos valores no hay información suficiente para aplicar la fórmula.

**Código relacionado:** `adelante_o2_datos([0.0,0.0998])`.

**Resultado esperado.** Se genera un `ValueError` que solicita al menos tres nodos. La solución es obtener una tercera medición o utilizar una fórmula compatible con los datos disponibles.

### Problema 5. Paso nulo en la fórmula centrada de orden cuatro

**Planteamiento.** Se intenta calcular la derivada con (h=0).

**¿Por qué es incorrecto?** La fórmula divide entre (12h), y además necesita puntos separados alrededor de (x). Con paso cero no hay separación y el denominador es cero.

**Código relacionado:** `centrada_o4(...,1,0)`.

**Resultado esperado.** Se genera un `ValueError` que indica que el paso debe ser positivo. Se debe proporcionar un valor (h>0).

---

## 5.6 Extrapolación de Richardson

### Problema 1. Mejorar una derivada mediante Richardson

**Planteamiento.** Aproximar la derivada de (sin(x)) en (x=1) usando diferencias centradas con pasos 0.2 y 0.1, y después mejorar el resultado.

**Procedimiento y explicación.**
1. Se calcula una primera aproximación con (h=0.2).
2. Se calcula otra con el paso más pequeño (h=0.1).
3. La diferencia centrada tiene error principal de orden (h^2), por eso se usa (p=2).
4. Se combinan las aproximaciones mediante (D_R=D(h/2)+(D(h/2)-D(h))/(2^p-1)).

**Código relacionado:** `diff_centrada` y `richardson(d1,d2,2)` en `src/06_richardson.py`.

**Resultado e interpretación.** La extrapolación reduce el error principal de la aproximación inicial. El resultado mejorado se acerca más a la derivada real que las aproximaciones individuales, siempre que los pasos estén en una región donde se cumpla el comportamiento de error supuesto.

### Problema 2. Mejorar la integral de (e^x) con trapecios

**Planteamiento.** Aproximar la integral de (e^x) en ([0,1]) con una partición gruesa y otra más fina, y combinar los resultados mediante Richardson.

**Procedimiento y explicación.**
1. Se calcula el trapecio simple usando los extremos.
2. Se calcula una segunda aproximación con un punto intermedio.
3. La regla trapezoidal compuesta tiene error principal de orden (h^2), así que se usa (p=2).
4. Se combinan las dos aproximaciones para cancelar el término principal del error.

**Código relacionado:** cálculo de `t1`, `t2` y llamada a `richardson(t1,t2,2)`.

**Resultado e interpretación.** El valor extrapolado mejora la aproximación trapezoidal inicial. La idea es aprovechar dos cálculos con diferente tamaño de paso para estimar y reducir el error sistemático.

### Problema 3. Refinamiento multinivel para la derivada de (cos(x))

**Planteamiento.** Obtener una aproximación mejorada de la derivada de (cos(x)) en (x=0.5), a partir de diferencias centradas calculadas con pasos 0.4, 0.2 y 0.1.

**Procedimiento y explicación.**
1. Se calculan tres aproximaciones base con pasos progresivamente menores.
2. Se combinan los valores vecinos para formar un primer nivel de extrapolación.
3. Se vuelven a combinar dos valores del primer nivel con un orden de error mayor.
4. La función `multinivel` automatiza estas dos etapas.

**Código relacionado:** `multinivel(ds)`.

**Resultado e interpretación.** El refinamiento multinivel busca cancelar sucesivamente los términos dominantes del error. Es importante que los pasos sigan una secuencia coherente y que las aproximaciones correspondan al mismo punto y a la misma función.

### Problema 4. Orden de extrapolación negativo

**Planteamiento.** Se llama a Richardson con (p=-1).

**¿Por qué es incorrecto?** El orden (p) representa el exponente asociado al comportamiento del error y debe ser positivo en esta implementación. Un valor negativo no corresponde a la condición requerida por la función.

**Código relacionado:** `richardson(0.5367,0.5394,-1)`.

**Resultado esperado.** Se genera un `ValueError` que indica que el orden debe ser positivo. Se debe utilizar el orden teórico correspondiente al método aplicado.

### Problema 5. Datos insuficientes para el segundo nivel

**Planteamiento.** Se intenta ejecutar `multinivel` con solo dos aproximaciones base.

**¿Por qué es incorrecto?** El procedimiento multinivel implementado necesita al menos tres valores para construir los pares del primer nivel y después formar el segundo nivel.

**Código relacionado:** `multinivel([0.5367,0.5394])`.

**Resultado esperado.** Se genera un `ValueError` que solicita al menos tres valores base. Se deben calcular más aproximaciones con pasos distintos y compatibles.

---

## Recomendaciones para estudiar y exponer

- Antes de ejecutar un programa, identifica qué magnitud se desea calcular: área, trabajo, primera derivada o segunda derivada.
- Comprueba que los datos cumplen los requisitos del método: número de subintervalos, paso positivo, nodos suficientes y dominio de la función.
- Lee el código relacionando cada línea con la fórmula matemática.
- En los casos incorrectos, explica qué condición falla y por qué el programa debe detenerse en lugar de entregar un resultado engañoso.
- No confundas una aproximación numérica con un valor exacto. La precisión depende del método, del tamaño de paso, de los datos y de los errores de redondeo.
