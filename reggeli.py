vendegek_szama = int(input("adja meg a vendégek számát \n"))
meglevo_tojasok_szama = int(input("adja meg a raktarban levo tojasok szamat \n"))

mennyi_tojas_kell = vendegek_szama * 3 * 1.1

if meglevo_tojasok_szama >= mennyi_tojas_kell:
    print("nem kell tojast venni")
else:
    vasarolando_tojasok_szama = mennyi_tojas_kell - meglevo_tojasok_szama
    if int(vasarolando_tojasok_szama) == 0:
        print(f"ennyi vendeghez meg {int(vasarolando_tojasok_szama) + 1} tojas kell meg")
    else: 
        print(f"ennyi vendeghez meg {int(vasarolando_tojasok_szama)} tojasra van meg szukseg")