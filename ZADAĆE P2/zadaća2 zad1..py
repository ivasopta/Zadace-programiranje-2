"""Koristeći listu imena iz prethodnog zadatka svakom
studentu generirati nasumičnu ocjenu od 1 do 5.
Prebrojati u rječnik koliko ima kojih ocjena.
Izračunati postotak prolaznosti. (sve ocjene veće od 1)"""


import random

imena = ["Miro", "Stjepan", "Josip", "Toni", "Robert", "Marko", "Ljubo", "Josipa", "Magdalena", "Ivana", "Stipe", "Emanuel", "Petar", "Ivan", "Luka", "Filip", "Lara", "Laura", "Mario", "Ana", "Marija", "Nikolina", "Andrija", "Slaven", "Sebastian", "Marko", "Frano", "Stipan", "Eugen", "Toni", "Dražan", "Matej", "Nives", "Nemanja", "Sara", "Ružica", "Gabrijel", "Darian", "Ivana", "Ivan Stjepan", "Kristian", "Josip", "Tomislav", "Jovan", "Gabrijel", "Mia", "Ante", "Josip", "Ante", "Josip", "Danijel", "Goran", "Zoran Ivan", "Franjo Francisko", "Sergej", "Matej", "Marin", "Sara", "Josip", "Stjepan", "Iva", "Marko", "Sara", "Krešimir", "Magdalena", "Marko", "Mirko", "David", "Ema", "Paul", "Sven", "Natalija", "Petar", "Emanuel", "Helena", "Antonio", "Petar"]

studenti = {}
for ime in imena:
    studenti[ime] = random.randint(1, 5)

for ime in studenti:
    print(ime, "-", studenti[ime])

brojac_ocjena = {}
for ime in studenti:
    ocjena = studenti[ime]
    if ocjena in brojac_ocjena:
        brojac_ocjena[ocjena] += 1
    else:
        brojac_ocjena[ocjena] = 1

print("\nBroj ocjena po vrijednosti:")
for ocjena in brojac_ocjena:
    print("Ocjena", ocjena, ":", brojac_ocjena[ocjena], "studenata")

prolaznih = 0
for ime in studenti:
    if studenti[ime] > 1:
        prolaznih += 1

ukupno = len(imena)
postotak = prolaznih / ukupno * 100

print("\nUkupno studenata:", ukupno)
print("Prolaznih studenata:", prolaznih)
print("Postotak prolaznosti:", round(postotak, 2), "%")
