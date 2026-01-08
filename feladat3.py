import random

months = ["Január", "Február", "Március", "Április", "Május", "Június",
          "Július", "Augusztus", "Szeptember", "Október", "November", "December"]

temps = [random.randint(-20, 40) for _ in range(12)]  

print("Havi átlaghőmérsékletek:", temps)

fagyos = sum(1 for t in temps if t < 0)
atlag = sum(temps) / len(temps)
max_temp = max(temps)
min_temp = min(temps)

print("Fagyos hónapok száma (0°C alatt):", fagyos)
print("Éves átlaghőmérséklet:", f"{atlag:.2f}", "°C")
print("Legmelegebb hónap:", months[temps.index(max_temp)], "->", max_temp, "°C")
print("Leghidegebb hónap:", months[temps.index(min_temp)], "->", min_temp, "°C")

for i, t in enumerate(temps):
    if t > 30:
        print("Hőség volt ebben a hónapban!", months[i], "->", t, "°C")
