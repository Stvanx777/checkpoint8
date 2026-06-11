# Metodo de Euler y Separacion de Variables

## Problema

Resolver la ecuacion diferencial:

dy/dt = y

con la condicion inicial:

y(0) = 1

## Solucion Analitica

Usando separacion de variables:

dy/y = dt

Integrando ambos lados:

ln(y) = t + C

Aplicando la condicion inicial y(0)=1:

C = 0

Por lo tanto:

y(t) = e^t

## Metodo de Euler

Se utilizo el metodo de Euler para aproximar la solucion en el intervalo [0,1] con un paso h = 0.2.

Formula utilizada:

y(n+1) = y(n) + h*f(tn, yn)

donde:

f(t,y) = y

## Resultado

El programa muestra una comparacion entre la solucion aproximada por Euler y la solucion exacta.