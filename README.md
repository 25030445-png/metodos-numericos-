# Problemario de Métodos Numéricos — Tema 5
**Integración y diferenciación numérica**  
Ingeniería en Sistemas Automotrices · Métodos Numéricos · ITESA

Repositorio académico con ejercicios programados en Python. Cada subtema contiene **3 ejercicios correctos y 2 casos incorrectos**. Los casos incorrectos son intencionales: muestran validaciones y errores que un programa debe detectar.

## Contenido
| Carpeta/archivo | Contenido |
|---|---|
| `src/01_newton_cotes.py` | Fórmulas cerradas de Newton-Cotes y regla de Boole |
| `src/02_trapecio.py` | Regla trapezoidal compuesta y datos experimentales |
| `src/03_simpson.py` | Simpson 1/3 y Simpson 3/8 |
| `src/04_diferenciacion.py` | Diferencias hacia adelante, centrada y segunda derivada |
| `src/05_high_accuracy.py` | Diferencias de alta precisión y fórmulas en fronteras |
| `src/06_richardson.py` | Extrapolación de Richardson y refinamiento multinivel |
| `docs/problemas.md` | Desarrollo, procedimiento, código relacionado e interpretación de los 30 problemas (3 correctos y 2 casos de validación por subtema) |\n| `docs/conclusiones.md` | Conclusiones por ejercicio y conclusión general |
| `docs/notas_de_verificacion.md` | Diferencias detectadas al verificar algunos resultados del documento base |

## Requisitos
- Python 3.9 o superior
- NumPy

Instalación:
```bash
python -m pip install -r requirements.txt
```

## Cómo ejecutar
Desde la carpeta del repositorio:
```bash
python src/01_newton_cotes.py
python src/02_trapecio.py
python src/03_simpson.py
python src/04_diferenciacion.py
python src/05_high_accuracy.py
python src/06_richardson.py
```

Los ejercicios incorrectos están dentro de `try/except`: el programa muestra el mensaje de validación y continúa. No representan resultados matemáticos válidos. Revisa también `docs/notas_de_verificacion.md`, donde se señalan dos diferencias entre los resultados impresos en el documento base y la ejecución directa de las fórmulas.

## Organización de cada ejercicio
1. Planteamiento y datos.
2. Método numérico aplicado.
3. Código Python.
4. Resultado o mensaje de error esperado.
5. Interpretación y conclusión.

## Autor
**Jorge Fernando Dávila Campuzano**  
Ingeniería en Sistemas Automotrices · ITESA  
Métodos Numéricos — Tema 5

> Material elaborado con fines académicos. Los resultados numéricos pueden variar ligeramente por redondeo de punto flotante.
