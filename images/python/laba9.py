import math

a, b, h = -3.0, 0.0, 0.1
x = a

print(f"{'x':>10} | {'y':>14}")
print("-" * 27)

while x <= b + 1e-9:
    if x > -1.0 + 1e-9:
        y = 1.0 / ((x + 1.0) * math.sqrt(x**2 + 1.0))
    else:
        ln_x = math.log(abs(x))
        y = -((ln_x**3) + 1.5 * (ln_x**2) + 1.5 * ln_x + 0.75) / (2.0 * x**2)
    print(f"{x:10.4f} | {y:14.6f}")
    x = round(x + h, 10)