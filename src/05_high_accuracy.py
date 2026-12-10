"""Tema 5.5 — Fórmulas High Accuracy: 3 ejercicios correctos y 2 incorrectos."""
import numpy as np

def centrada_o4(f,x,h):
    if h<=0: raise ValueError("h debe ser positivo.")
    return (-f(x+2*h)+8*f(x+h)-8*f(x-h)+f(x-2*h))/(12*h)

def adelante_o2(f,x,h):
    if h<=0: raise ValueError("h debe ser positivo.")
    return (-3*f(x)+4*f(x+h)-f(x+2*h))/(2*h)

def atras_o2(f,x,h):
    if h<=0: raise ValueError("h debe ser positivo.")
    return (3*f(x)-4*f(x-h)+f(x-2*h))/(2*h)

def adelante_o2_datos(y):
    if len(y)<3: raise ValueError("La fórmula hacia adelante O(h²) necesita tres nodos.")
    return True

if __name__=="__main__":
    print("5.5 HIGH ACCURACY")
    print("Correcto 1 | centrada O(h^4), exp(x/2):",round(centrada_o4(lambda x:np.exp(x/2),1,.1),6))
    print("Correcto 2 | adelante O(h^2), sin(x) en 0:",round(adelante_o2(np.sin,0,.1),4))
    print("Correcto 3 | atrás O(h^2), x^3 en 2:",round(atras_o2(lambda x:x**3,2,.1),4))
    try: adelante_o2_datos([0.0,.0998])
    except ValueError as e: print("Incorrecto 4 | validación:",e)
    try: centrada_o4(lambda x:np.exp(x/2),1,0)
    except ValueError as e: print("Incorrecto 5 | validación:",e)
