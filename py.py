print("hello word")
for i in range(10):
    if i % 2 == 0:
        print(i)
    elif i == 3:
        print(i, " bu 3'tür.")
    elif i == 4:
        print(i, " bu 3'tür.")
    else:
        print("Bu değer tek sayı: ", i)

liste = ["kedi", 4, 5, True]
print("liste ", liste)

liste2 = [1, "3fdafda", 5, 7, 9]
for i in liste2:
    print(i)

liste2.append("sonEleman")

liste2.insert(1, "2")

liste2.remove("3fdafda")

print(liste2)

liste2.pop()
x = liste2.pop()
print(x)
print(liste2)

print(len(liste2))

liste2[2] = "3."

print(liste2)

liste2[len(liste2) -1] = "son eleman"
liste2[-1] = "asd"

print(liste2[len(liste2) -1] )

liste2[-2] = 3
print(liste2)

print(bool(liste2))

print(liste2[1:4])

# TUPLE
tpl = (1, 3, 3, 3, 2, 4)
print(tpl)
print(tpl.count(3), " adet 3 var.")
print(tpl.index(3))

tpl2 = (5, )
print(tpl2[0])

tuple3 = ("fare", "ekran", "klavye")
a, b, c = tuple3
print(tuple3)
print(a, " - ", b, " - ", c)

# Dict - sözlük
kisi = {
    "ad": "özkan",
    "yas": 29,
    "il": "Antalya"
}

kisi["meslek"] ="Öğretmen"
del kisi["il"]
print(kisi)

for k, b in kisi.items():
    print("Key: ", k, " - Value: ", b)

print(kisi["ad"])

print(kisi.get("soyad", "Soyad adında bi key bulunamadı!"))

print(kisi.keys())
print(kisi.values())

# kume
kume1 = {3, 3, 5, 6, "test"}
kume2 = {1, 3, "test2"}

print(kume1)
print(kume2)
print(kume1 | kume2)
print(kume1 & kume2)
print(kume1 - kume2)

kume1.discard(3)
kume1.add(33)
print(kume1)



