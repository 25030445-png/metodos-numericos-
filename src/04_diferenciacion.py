"""Tema 5.4 — Diferenciación numérica: 3 ejercicios correctos y 2 incorrectos."""
import numpy as np

def centrada(f,x,h):
    if h<=0: raise ValueError("h debe ser positivo.")
    return (f(x+h)-f(x-h))/(2*h)

def adelante(f,x,h):
    if h<=0: raise ValueError("h debe ser positivo.")
    return (f(x+h)-f(x))/h

def segunda(f,x,h):
    if h<=0: raise ValueError("h debe ser positivo.")
    return (f(x+h)-2*f(x)+f(x-h))/h**2

def centrada_log(x,h):
    if x-h<=0: raise ValueError("El nodo x-h está fuera del dominio real de ln(x).")
    return (np.log(x+h)-np.log(x-h))/(2*h)

if __name__=="__main__":
    print("5.4 DIFERENCIACIÓN NUMÉRICA")
    print("Correcto 1 | d/dx ln(x), x=2.5:",round(centrada(np.log,2.5,.1),4))
    print("Correcto 2 | d/dx exp(-2x), x=.5:",round(adelante(lambda x:np.exp(-2*x),.5,.05),4))
    print("Correcto 3 | segunda derivada sin(2x), x=.5:",round(segunda(lambda x:np.sin(2*x),.5,.05),4))
    try: segunda(lambda x:np.sin(2*x),.5,0)
    except ValueError as e: print("Incorrecto 4 | validación:",e)
    try: centrada_log(.05,.1)
    except ValueError as e: print("Incorrecto 5 | validación:",e)
