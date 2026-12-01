imagen = [
    [40.0, 60.0, 90.0, 110.0],
    [60.0, 0.0, 0.0, 150.0],
    [70.0, 0.0, 0.0, 160.0],
    [90.0, 90.0, 120.0, 180.0],
]

x1 = x2 = x3 = x4 = 0.0
tolerancia = 0.1
max_iteraciones = 100
iteraciones = 0
error = 0.0
convergio = False

print(f"{'Iteracion':>9} {'x1':>10} {'x2':>10} {'x3':>10} {'x4':>10} {'E':>10}")
print(f"{0:>9} {x1:>10.4f} {x2:>10.4f} {x3:>10.4f} {x4:>10.4f} {'—':>10}")

for k in range(1, max_iteraciones + 1):
    x1_ant, x2_ant, x3_ant, x4_ant = x1, x2, x3, x4

    x1 = (120.0 + x2 + x3) / 4.0
    x2 = (240.0 + x1 + x4) / 4.0
    x3 = (160.0 + x1 + x4) / 4.0
    x4 = (280.0 + x2 + x3) / 4.0

    d1 = abs(x1 - x1_ant)
    d2 = abs(x2 - x2_ant)
    d3 = abs(x3 - x3_ant)
    d4 = abs(x4 - x4_ant)
    error = max(d1, d2, d3, d4)
    iteraciones = k

    print(f"{k:>9} {x1:>10.4f} {x2:>10.4f} {x3:>10.4f} {x4:>10.4f} {error:>10.4f}")

    if error < tolerancia:
        convergio = True
        break

if convergio:
    print(f"\nSe cumplio la tolerancia en {iteraciones} iteraciones. E = {error:.4f}")
else:
    print(f"\nNo se alcanzo el criterio de parada en {max_iteraciones} iteraciones. E = {error:.4f}")

imagen[1][1] = x1
imagen[1][2] = x2
imagen[2][1] = x3
imagen[2][2] = x4

print("\nImagen restaurada:")
for fila in imagen:
    print(" ".join(f"{pixel:10.4f}" for pixel in fila))

r1 = abs(4 * x1 - x2 - x3 - 120)
print(f"\nResiduo r1 = {r1:.4f}")