print("""
**************
En Yüksek Sayı
**************


""")

a = int(input("1.Sayıyı Giriniz"))
b = int(input("2.Sayıyı Giriniz"))
c = int(input("3. Sayıyı Giriniz"))

if a>b and a>c:
    print("En büyük sayı:", a)
elif b>c and b>a:
    print("En büyük sayı:", b)
elif c>a and c>b:
    print("En büyük sayı:", c)

