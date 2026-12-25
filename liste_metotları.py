#Liste Fonksiyonları
#len() -> Listenin uzunluğunu verir.
liste = [5,8,7,0,9]
print(liste , len(liste))

#append() -> Listenin sonuna eleman ekler.
liste.append(17)
print(liste, len(liste))

#insert() -> Listede araya eleman ekler.
liste.insert(3,185)
print(liste, len(liste))

#remove() -> Listeden eleman siler.
liste.remove(17)
print(liste, len(liste))

#pop() -> Listeden verilen indexteki elemanı siler.
liste.pop(2)
print(liste, len(liste))
