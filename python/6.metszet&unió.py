#metszet
lista = [1, 2, 3, 4, 5]
lista2 = [1, 2, 5]
halmaz = set()
for i in lista:
    for k in lista2:
        if i == k:
            halmaz.add(i)
print(halmaz)
#unió
lista1 = [1,2,3,4,5,6,7,8,9]
lista12 = [11,32,43,5,7,2,10,4]
unio = []
for t in lista1:
    unio.append(t)
for u in lista12:
    if u not in unio:
        unio.append(u)
print(unio)