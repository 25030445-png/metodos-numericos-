"""Tema 5.6 — Extrapolación de Richardson: 3 ejercicios correctos y 2 incorrectos."""
import numpy as np

def diff_centrada(f,x,h):
    if h<=0: raise ValueError("h debe ser positivo.")
    return (f(x+h)-f(x-h))/(2*h)

def richardson(a_h1,a_h2,p):
    if p<=0: raise ValueError("El orden p debe ser positivo.")
    return a_h2+(a_h2-a_h1)/(2**p-1)

def multinivel(valores,p=2):
    if len(valores)<3: raise ValueError("Para construir el nivel 2 se requieren al menos tres valores base.")
    nivel1=[richardson(valores[i],valores[i+1],p) for i in range(len(valores)-1)]
    return richardson(nivel1[0],nivel1[1],p+2)

if __name__=="__main__":
    print("5.6 EXTRAPOLACIÓN DE RICHARDSON")
    d1=diff_centrada(np.sin,1,.2); d2=diff_centrada(np.sin,1,.1)
    print("Correcto 1 | derivada mejorada:",round(richardson(d1,d2,2),6))
    t1=(1/2)*(np.exp(0)+np.exp(1))
    t2=(.5/2)*(np.exp(0)+2*np.exp(.5)+np.exp(1))
    print("Correcto 2 | integral exp(x) [0,1]:",round(richardson(t1,t2,2),4))
    ds=[diff_centrada(np.cos,.5,h) for h in [.4,.2,.1]]
    print("Correcto 3 | multinivel cos(x):",round(multinivel(ds),6))
    try: richardson(.5367,.5394,-1)
    except ValueError as e: print("Incorrecto 4 | validación:",e)
    try: multinivel([.5367,.5394])
    except ValueError as e: print("Incorrecto 5 | validación:",e)
