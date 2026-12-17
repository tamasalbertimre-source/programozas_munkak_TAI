lista = [2, 4, 1, 54, 32, 61]
krit = 10
dontes = False
darab = 0
for i in lista:
    if darab > 0:
        dontes = True
    if i > krit:
        darab+= 1
print(dontes)