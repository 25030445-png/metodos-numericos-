"""Tema 5.2 — Regla trapezoidal: 3 ejercicios correctos y 2 incorrectos."""
import numpy as np

def trapecio_compuesto(f,a,b,n):
    if not isinstance(n,int) or n<=0: raise ValueError("n debe ser un entero positivo.")
    if b<=a: raise ValueError("El límite superior debe ser mayor.")
    h=(b-a)/n; x=np.linspace(a,b,n+1); y=f(x)
    return h/2*(y[0]+2*np.sum(y[1:-1])+y[-1])

def trapecio_datos(x,y):
    x=np.asarray(x,dtype=float); y=np.asarray(y,dtype=float)
    if len(x)!=len(y) or len(x)<2: raise ValueError("x e y deben tener igual longitud y al menos dos datos.")
    if np.any(np.diff(x)<=0): raise ValueError("Los valores de x deben ser estrictamente crecientes.")
    return np.sum(np.diff(x)*(y[:-1]+y[1:])/2)

def validar_paso_uniforme(x):
    pasos=np.diff(x)
    if len(pasos)<1 or not np.allclose(pasos,pasos[0]):
        raise ValueError("Los datos no tienen paso uniforme; use trapecios individuales.")
    return True

if __name__=="__main__":
    print("5.2 REGLA TRAPEZOIDAL")
    print("Correcto 1 | integral e^x [0,2], n=4:",round(trapecio_compuesto(np.exp,0,2,4),4))
    print("Correcto 2 | integral ln(x) [1,3], n=4:",round(trapecio_compuesto(np.log,1,3,4),4))
    x=[0,.5,1,1.5,2]; F=[0,45,80,95,60]
    print("Correcto 3 | trabajo mecánico:",round(trapecio_datos(x,F),4),"J")
    try: trapecio_compuesto(np.exp,0,2,3.5)
    except ValueError as e: print("Incorrecto 4 | validación:",e)
    try: validar_paso_uniforme([0,1,3,6])
    except ValueError as e: print("Incorrecto 5 | validación:",e)
