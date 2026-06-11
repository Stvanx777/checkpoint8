import math

# Parametros
h = 0.2
t = 0
y = 1

print("Metodo de Euler")
print("t\tEuler\t\tExacta")

while t <= 1:
    exacta = math.exp(t)
    print(f"{t:.1f}\t{y:.6f}\t{exacta:.6f}")

    y = y + h * y
    t = round(t + h, 1)