"""Tema 5.3 — Simpson 1/3 y 3/8: 3 ejercicios correctos y 2 incorrectos."""
import numpy as np

def simpson_13(f,a,b,n):
    if not isinstance(n,int) or n<2 or n%2:
        raise ValueError("Simpson 1/3 requiere n entero, par y >= 2.")
    h=(b-a)/n; x=np.linspace(a,b,n+1); y=f(x)
    return h/3*(y[0]+4*np.sum(y[1:-1:2])+2*np.sum(y[2:-1:2])+y[-1])

def simpson_38(f,a,b,n):
    if not isinstance(n,int) or n<3 or n%3:
        raise ValueError("Simpson 3/8 requiere n entero, positivo y múltiplo de 3.")
    h=(b-a)/n; x=np.linspace(a,b,n+1); y=f(x)
    s=y[0]+y[-1]
    for i in range(1,n): s+=(2 if i%3==0 else 3)*y[i]
    return 3*h/8*s

if __name__=="__main__":
    print("5.3 REGLAS DE SIMPSON")
    print("Correcto 1 | Simpson 1/3 cúbica:",round(simpson_13(lambda x:3*x**3-x+2,1,3,4),4))
    print("Correcto 2 | Simpson 1/3 integral:",round(simpson_13(lambda x:1/np.sqrt(1+x**3),0,2,6),4))
    print("Correcto 3 | Simpson 3/8:",round(simpson_38(lambda x:x*np.exp(x),0,1.5,3),4))
    try: simpson_13(lambda x:x**2,0,1,0)
    except ValueError as e: print("Incorrecto 4 | validación:",e)
    try: simpson_38(lambda x:x**2,0,1,7)
    except ValueError as e: print("Incorrecto 5 | validación:",e)
