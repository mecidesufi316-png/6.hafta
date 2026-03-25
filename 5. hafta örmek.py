students= []
while True:
    name = input("isim(çikiş: q): ").strip()
    if name.lower() == "q":                    #Eğer kullanıcı “q” (küçük veya büyük harf farketmez) girerse → çık.
        break
    if not name:
        continue                                     #döngünün başına geri gider

    raw = input("Not (0-100):").strip()
    if not raw .isdigit():                        #girilen değer sayı değilse başa dön
        continue
    grade =int(raw)                                 #Metin olarak aldığımız sayıyı integer (tam sayı) yapıyoruz.
    if not (0<= grade <= 100):
        continue
    students.append((name, grade ))

    #1)Sıralama
    sirali = sorted(students, key=lambda x: x[0])
    print("isme göre sirali:",sirali)

    #2) En yüksek
    en_yuksek =max(students,key=lambda x: x[1])
    print("En yüksek:",en_yuksek)

    #3)En düşük
    en_dusuk =min(students,key=lambda x: x[1])
    print("En düşük:",en_dusuk)

    #4)Ortalama
    toplam=sum([s[1]for s in students])
    ortalama=toplam / len(students)
    print("ortalama:",ortalama)
    


