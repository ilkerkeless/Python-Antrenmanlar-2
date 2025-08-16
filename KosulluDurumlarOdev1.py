print("""
********************
Boy Kitle İndeksi 
********************
""")

boy = float(input("Boyunuzu Giriniz:"))
kilo = float(input("Kilonuzu Giriniz:"))
bki = (kilo/(boy*boy))

if bki <= 18.5:
    print("Zayıf")
elif bki > 18.5 and bki <= 24.9:
    print("Normal")
elif bki>24.9 and bki<=30:
    print("Fazla Kilolu")
elif bki>30:
    print("Obez")


