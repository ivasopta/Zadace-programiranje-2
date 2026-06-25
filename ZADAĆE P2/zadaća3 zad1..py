"""Podatke iz datoteke rezultati.csv učitati kao listu
ntorki oblika (ime, prezime, bodovi).
Iterirati kroz sve studente i ispisati samo one koji
su položili ispit (br. bodova veci od 49)"""

import random

studenti = [
    ("Miro", "Horvat"),
    ("Stjepan", "Kovač"),
    ("Josip", "Babić"),
    ("Toni", "Marić"),
    ("Robert", "Novak"),
    ("Marko", "Jurić"),
    ("Ljubo", "Perić"),
    ("Josipa", "Tomić"),
    ("Magdalena", "Blažević"),
    ("Ivana", "Kovačević"),
    ("Stipe", "Knežević"),
    ("Emanuel", "Vuković"),
    ("Petar", "Majić"),
    ("Ivan", "Ćorić"),
    ("Luka", "Filipović"),
]

studenti_ocjene = {}
for ime, prezime in studenti:
    studenti_ocjene[(ime, prezime)] = random.randint(1, 5)

sortirani = sorted(studenti_ocjene, key=lambda x: x[1])

print("Studenti sortirani po prezimenu:")
for ime, prezime in sortirani:
    ocjena = studenti_ocjene[(ime, prezime)]
    print(prezime, ime, "-", ocjena)

bodovni_rang = {
    "Nedovoljan": 0,
    "Dovoljan": 0,
    "Dobar": 0,
    "Vrlodobar": 0,
    "Izvrstan": 0
}

for ime, prezime in studenti_ocjene:
    ocjena = studenti_ocjene[(ime, prezime)]
    postotak = ocjena / 5 * 100

    if postotak < 50:
        bodovni_rang["Nedovoljan"] += 1
    elif postotak < 65:
        bodovni_rang["Dovoljan"] += 1
    elif postotak < 80:
        bodovni_rang["Dobar"] += 1
    elif postotak < 90:
        bodovni_rang["Vrlodobar"] += 1
    else:
        bodovni_rang["Izvrstan"] += 1

print("\nBodovni rang:")
for rang in bodovni_rang:
    print(rang, "-", bodovni_rang[rang], "studenata")

