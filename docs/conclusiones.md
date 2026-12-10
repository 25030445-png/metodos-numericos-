# Conclusiones de los ejercicios — Tema 5

Este documento explica qué demuestra cada ejercicio. Los casos incorrectos son pruebas de validación: el resultado correcto del programa es detectar el problema y detener ese cálculo con un mensaje claro.

## 5.1 Integración de Newton-Cotes
1. **Correcto — Polinomio cúbico:** la fórmula cerrada de cuatro puntos (Simpson 3/8) reproduce el área exacta de un polinomio de grado tres; se obtiene 28.5000. Se comprueba que el método es exacto para ese grado.
2. **Correcto — Regla de Boole:** cinco nodos equiespaciados aproximan la integral de la exponencial. El valor calculado se aproxima a 1.7293; aumentar la información de la función mediante nodos permite una buena aproximación.
3. **Correcto — Raíz cuadrada:** la regla de tres puntos entrega aproximadamente 4.6623 frente a 4.6667. La pequeña diferencia es el error de aproximación numérica.
4. **Incorrecto — Orden 8:** no se debe solicitar un conjunto de pesos que el programa no implementa. La validación evita aplicar una fórmula no definida en la rutina.
5. **Incorrecto — 1/x en x=0:** el extremo contiene una singularidad. La integral impropia requiere un tratamiento distinto; una fórmula cerrada que evalúa directamente el extremo no puede usar ese valor.

## 5.2 Regla trapezoidal
1. **Correcto — e^x:** al ser convexa, las cuerdas quedan por encima de la curva y el método sobreestima la integral.
2. **Correcto — ln(x):** la función es cóncava hacia abajo en el intervalo; los trapecios quedan por debajo y subestiman ligeramente el área.
3. **Correcto — Trabajo mecánico:** integrar fuerza respecto al desplazamiento permite estimar el trabajo en joules a partir de mediciones discretas.
4. **Incorrecto — n=3.5:** el número de subintervalos debe ser un entero positivo; no es posible construir tres y medio trapecios en la partición.
5. **Incorrecto — paso variable:** la fórmula compuesta con un único h supone nodos equiespaciados. Con pasos diferentes se debe sumar el área de cada trapecio usando su propio ancho.

## 5.3 Reglas de Simpson
1. **Correcto — Simpson 1/3:** con n par, la regla integra exactamente el polinomio cúbico planteado; el resultado es 60.0000.
2. **Correcto — Integral no elemental:** Simpson 1/3 permite estimar una integral sin una primitiva elemental sencilla. El refinamiento de la partición mejora la aproximación.
3. **Correcto — Simpson 3/8:** requiere bloques de tres subintervalos y utiliza cuatro nodos por bloque; el ejemplo produce una aproximación cercana al valor analítico.
4. **Incorrecto — n=0:** aunque cero es par, no forma una partición válida. Simpson 1/3 necesita al menos dos subintervalos.
5. **Incorrecto — n=7 en Simpson 3/8:** siete no es múltiplo de tres; queda un tramo sin bloque completo y la fórmula no se puede aplicar directamente a toda la partición.

## 5.4 Diferenciación numérica
1. **Correcto — diferencia centrada:** utiliza información a ambos lados del punto y aproxima la derivada de ln(x) con un error pequeño.
2. **Correcto — hacia adelante:** es útil cuando solo se dispone de valores posteriores al punto. Su error de truncamiento es de orden O(h).
3. **Correcto — segunda derivada:** la fórmula centrada estima la curvatura local de sin(2x), con resultado cercano al valor analítico.
4. **Incorrecto — h=0:** el denominador se vuelve cero; el cálculo no está definido y debe rechazarse antes de operar.
5. **Incorrecto — dominio de ln(x):** el punto x-h resulta negativo, fuera del dominio real del logaritmo. El esquema centrado no es válido con esos datos.

## 5.5 Fórmulas High Accuracy
1. **Correcto — centrada O(h^4):** el stencil de cinco puntos cancela términos de error de orden inferior y ofrece mayor precisión que la diferencia centrada básica.
2. **Correcto — adelante O(h^2):** en una frontera izquierda no hay datos a la izquierda; usar x, x+h y x+2h permite mantener precisión cuadrática.
3. **Correcto — atrás O(h^2):** en la frontera derecha se usan puntos anteriores, evitando evaluar fuera del intervalo disponible.
4. **Incorrecto — solo dos nodos:** la fórmula hacia adelante O(h^2) necesita tres valores. Con dos nodos no hay información suficiente.
5. **Incorrecto — h=0:** los puntos del stencil coinciden y el denominador se anula; se debe exigir un paso positivo.

## 5.6 Extrapolación de Richardson
1. **Correcto — derivada de seno:** combina dos aproximaciones con pasos distintos para cancelar el término dominante O(h^2) y elevar el orden de precisión.
2. **Correcto — regla trapezoidal:** combina dos aproximaciones trapezoidales con refinamiento de malla y reduce el error dominante; en este caso la extrapolación se relaciona con Simpson 1/3.
3. **Correcto — multinivel:** utiliza tres aproximaciones base para construir niveles sucesivos y mejorar la estimación de la derivada.
4. **Incorrecto — p negativo:** el exponente p describe el orden positivo del error. Un valor negativo no representa el supuesto de la fórmula y debe rechazarse.
5. **Incorrecto — datos insuficientes:** el nivel dos necesita al menos tres aproximaciones iniciales para construir dos valores en el primer nivel y uno en el segundo.

## Conclusión general
Los métodos de integración y diferenciación numérica permiten obtener estimaciones útiles cuando no es práctico resolver un problema de manera analítica o cuando se trabaja con datos experimentales. Sin embargo, la precisión depende de elegir correctamente el método, el tamaño de paso, el número de subintervalos y el dominio de la función. Los ejercicios incorrectos muestran que validar los datos y parámetros es tan importante como implementar la fórmula: un programa confiable no solo calcula, también identifica cuándo no debe calcular.
