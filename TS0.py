# -*- coding: utf-8 -*-
"""
Created on Wed Aug 12 20:26:34 2026

@author: Sofia Ferradans
"""

import matplotlib.pyplot as plt
import numpy as np

# Definiciones
fs = 1000 # Hz -> Frecuencia de muestreo
N = 1000 # Muestras
# Ts está en segundos -> en este caso Ts = 1 ms
# tiempo = N * 1 / fs -> tengo 1000 muestras entre 0 y 0.999 segundos
# w_0 = 2 * pi * ff

# Funciones

def mi_funcion_sen( vmax, dc, ff, ph, nn = N, fs = fs):
    
    tt = np.arange(N) / fs # da en segundos!
    xx = dc + vmax * np.sin( 2 * np.pi * ff * tt + ph)
    
    return(tt, xx)


# Script

# Primero pruebo con ff=3 a ver si dibuja la senoidal
# Después le paso las ff del Bonus

frecuencias = [3, 500, 999, 1001, 2001]

vmax = 1.5 # amplitud
dc = 0 # offset
ph = 0 # fase

for ff in frecuencias:
    
    tt, xx = mi_funcion_sen(vmax, dc, ff, ph, nn=N, fs=fs)
    
    plt.figure()
    plt.plot(tt, xx)
    plt.title("Señal de " + str(ff) + " Hz")
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Amplitud [V]")
    plt.grid()
    plt.show()
    
# Nyquist = fs / 2 = 500 Hz -> Aliasing?
# Frecuencia: velocidad angular -> frecuencia negativa: velocidad angular que
# gira en la dirección opuesta.