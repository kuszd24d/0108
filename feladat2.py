days = ["Hétfő", "Kedd", "Szerda", "Csütörtök", "Péntek", "Szombat", "Vasárnap"]
Lkoltesek = ["1200", "1500", "0", "900", "1400", "3150", "0"]

kolt = [int(x) for x in Lkoltesek]
osszeg = sum(kolt)
atlag = osszeg / len(kolt)

print("Napi átlagos költés:", round(atlag, 2), "Ft")
print("2000 Ft felett volt a költés", sum(1 for x in kolt if x > 2000), "alkalommal")

maxval = max(kolt)
maxnap = days[kolt.index(maxval)]
print("A legtöbbet költő nap:", maxnap, "->", maxval, "Ft")

try:
    zsep = int(input("Mennyi zsebpénzt adtak a hét elején? (Ft): "))
except ValueError:
    print("Hibás bevitel. Feltételezem 0 Ft-ot adtak.")
    zsep = 0

maradt = zsep - osszeg
if maradt > 0:
    print("Maradt a következő hétre:", maradt, "Ft")
elif maradt == 0:
    print("Nem maradt pénz a hét végén.")
else:
    print("Többet költöttek, mint a zsebpénz: túlköltés", abs(maradt), "Ft")
