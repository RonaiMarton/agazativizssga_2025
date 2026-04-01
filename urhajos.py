from urhajos_oszaly import Urhajos
urhajosok = []

with open('urhajos.txt', 'r', encoding='utf-8') as forrasfajl:
    next(forrasfajl)
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        nev = adatok[0]
        orszag = adatok[1]
        nem = adatok[2]
        szulev = int(adatok[3])
        urido = int(adatok[4])
        urhajos = Urhajos(nev, orszag, nem, szulev, urido)
        urhajosok.append(urhajos)

print("3.4. feladat")
print(f" ennyi urhajos van a listaban: {len(urhajosok)}")

print("3.5. feladat")
if Urhajos(nev, "ITA", nem, szulev, urido):
    print("van olasz az urhajosok kozott")

print("3.6 feladat")
no = []
for urhajos in urhajosok:
    if urhajos.nem == "N":
        no.append(urhajos.urido)

ossz_ido = sum(i for i in no)
atlag = ossz_ido / len(no)

print(f"a noi urhajosok atlagosan {round(atlag, 2)} napot toltottek az urben")


print("3.7. feladat")
legf = urhajosok[0]
legf_nev_lista = []
for i in urhajosok:
    if i.szulev > legf.szulev:
        legf = i
        legf_nev = i.nev
        legf_nev_lista.append(legf_nev)
print(f" a legfiatalabb urhajos: {legf_nev_lista}")