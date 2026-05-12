import random

def kozte(num1):
    if 4 <= num1 <= 8:
        return True
    else:
        return False

igaz = 0
for i in range(0, 151):
    # vizsgalat = kozte(random.randint(1, 12))
    # if vizsgalat == True:
    if kozte(random.randint(1, 12)) == True:
        igaz += 1

szazalek = igaz / 150 * 100

print(f"a 150 dobasbol {igaz} esett 4 es 8 koze")
print(f"ez az osszes dobas {round(szazalek, 2)}%-a")