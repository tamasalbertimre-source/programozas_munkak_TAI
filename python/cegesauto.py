auto = {}
autok = []
with open ("autok.txt","r",encoding = "UTF-8") as fajl:
    for sor in fajl:
        adatok = sor.strip().split()
        auto["nap"] = int(adatok[0])
        auto["ido"] = adatok[1]
        auto["rendszam"] = adatok[2]
        auto["szemely"] = adatok[3]
        auto["oraallas"] = int(adatok[4])
        auto["kibe"] = int(adatok[5])
        if adatok[5] == "0":
            auto["kibe_szoveg"] = "ki"
        else:
            auto["kibe_szoveg"] = "be"
        autok.append(auto)
        auto = {}
print(autok)
print(f'{len(autok)}')
print("2. feladat")
utolso_ki = 0
for index, i in enumerate(autok):
    if i["kibe"] == 0:
        utolso_ki = index
#print(utolso_ki)
print(f'{autok[utolso_ki]["nap"]}. nap rendszám: {autok[utolso_ki]["rendszam"]}')

print("3. feladat")
adott_nap = int(input("Nap: "))
print(f'Forgalom a(z) {adott_nap}-on')
napon = 0
for index, k in enumerate(autok):
    if k["nap"] == adott_nap:
        napon = index
        print(f'{autok[napon]["ido"]}, {autok[napon]["rendszam"]}, {autok[napon]["szemely"]}, {autok[napon]["kibe_szoveg"]}')

print("4. feladat")
kintvane = set()
for a in autok:
    if a["kibe"] == 0:
        kintvane.add(a["rendszam"])
    else:
        kintvane.remove(a["rendszam"])
print(f'A hónap végén {kintvane} autót nem hoztak vissza.')

print("5. feladat")
stat = {}
for w in autok:
    if stat.get(w["rendszam"], 0):
        stat[w["rendszam"]]["aktualis_km"] = w["oraallas"]
    else:
        stat[w["rendszam"]] = {}
        stat[w["rendszam"]]["kezdo_km"] = w["oraallas"]
        stat[w["rendszam"]]["aktualis_km"] = w["oraallas"]
#print(stat)   
for e in stat:
    print(f'{e} {stat[e]["aktualis_km"]-stat[e]["kezdo_km"]}')

print("6. feladat")
legtobb = 0

