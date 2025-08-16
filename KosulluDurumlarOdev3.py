print("""
**************************
Harf Notu Hesaplama
**************************


""")

vize1 = int(input("1.Vize Notunuzu Giriniz: "))
vize2 = int(input("2.Vize Notunuzu Giriniz: "))
final = int(input("Final Notunuzu Giriniz: "))
harfnotu = ((vize1 * 30/100)+(vize2 * 30/100)+(final * 40/100))

if harfnotu >=90:
    print("Harf Notunuz:AA")
elif harfnotu >=85:
    print("Harf Notunuz:BA")
elif harfnotu >=80:
    print("Harf Notunuz:BB")
elif harfnotu >=75:
    print("Harf Notunuz:BC")
elif harfnotu >=70:
    print("Harf Notunuz:CC")
elif harfnotu >=65:
    print("Harf Notunuz:CD")
elif harfnotu >=60:
    print("Harf Notunuz:DD")
else:
    print("Kaldınız")

