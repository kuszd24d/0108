Ljegyek = [2, 2, 4, 5, 5, 3] 

atlag = sum(Ljegyek) / len(Ljegyek)
print("Eredeti jegyek:", Ljegyek)
print("Eredeti átlag:", round(atlag, 2))

if abs((atlag - int(atlag)) - 0.5) < 1e-9:
    if input("Az átlag .5 — szeretnél javítani? (i/n): ").strip().lower().startswith('i'):

        try:
            jav = int(input("Javítás jegye (1-5): "))

        except ValueError:
            print("Hibás bevitel.")
            exit()

        if 1 <= jav <= 5 and jav > min(Ljegyek):
            Ljegyek[Ljegyek.index(min(Ljegyek))] = jav
            atlag = sum(Ljegyek) / len(Ljegyek)
            print("Javítva. Új jegyek:", Ljegyek)
            print("Új átlag:", round(atlag, 2))
            print("Félévi jegy:", int(atlag + 0.5))

        else:
            print("A javítás nem jobb, nincs változás.")
            print("Félévi jegy:", int(atlag))
    else:
        print("Nincs javítás — félévi jegy:", int(atlag))

else:
    print("Végső átlag:", round(atlag, 2))
    
    print("Félévi jegy:", int(atlag + 0.5))