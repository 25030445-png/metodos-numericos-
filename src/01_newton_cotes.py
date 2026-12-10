"""Tema 5.1 — Newton-Cotes: 3 ejercicios correctos y 2 incorrectos."""
import numpy as np

def simpson_38_cerrada(f, a, b):
    if b <= a:
        raise ValueError("El límite superior debe ser mayor que el inferior.")
    h = (b-a)/3
    x = np.linspace(a,b,4)
    y = f(x)
    return 3*h/8*(y[0]+3*y[1]+3*y[2]+y[3])

def boole(f,a,b):
    if b <= a:
        raise ValueError("Intervalo inválido.")
    h=(b-a)/4
    x=np.linspace(a,b,5); y=f(x)
    return 2*h/45*(7*y[0]+32*y[1]+12*y[2]+32*y[3]+7*y[4])

def simpson_13(f,a,b):
    h=(b-a)/2
    x=np.array([a,a+h,b]); y=f(x)
    return h/3*(y[0]+4*y[1]+y[2])

def newton_cotes_validar_orden(n):
    if n not in (1,2,3,4):
        raise ValueError("Orden fuera del conjunto implementado (n=1,2,3,4).")
    return True

def newton_cotes_validar_nodos(y):
    if not np.all(np.isfinite(y)):
        raise ValueError("Se detectó una singularidad en los nodos de evaluación.")
    return True

if __name__ == "__main__":
    print("5.1 NEWTON-COTES")
    # Correcto 1: cúbica, fórmula cerrada de cuatro puntos (Simpson 3/8).
    r=simpson_38_cerrada(lambda x: 2*x**3-3*x**2+5,0,3)
    print("Correcto 1 | cúbica [0,3]:", round(r,4), "| esperado: 28.5000")
    # Correcto 2: regla de Boole para exponencial.
    r=boole(lambda x: np.exp(-x/2),0,4)
    print("Correcto 2 | Boole exp(-x/2):", round(r,4), "| referencia: 1.7293")
    # Correcto 3: Simpson 1/3 para raíz.
    r=simpson_13(lambda x: np.sqrt(x+1),0,3)
    print("Correcto 3 | raíz [0,3]:", round(r,4), "| referencia: 4.6667")
    # Incorrecto 4: orden no implementado.
    try: newton_cotes_validar_orden(8)
    except ValueError as e: print("Incorrecto 4 | validación:", e)
    # Incorrecto 5: f(x)=1/x evaluada en x=0.
    try:
        with np.errstate(divide="ignore", invalid="ignore"):
            y=1/np.linspace(0,2,3)
        newton_cotes_validar_nodos(y)
    except ValueError as e: print("Incorrecto 5 | validación:", e)
