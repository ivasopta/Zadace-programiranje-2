"""Definirati dvije funkcije koje kao parametar primaju
ime ali vraćaju različitu poruku dobrodošlice.
Jedna neka ispisuje “Pozdrav {ime}!”, a druga “Dobrodošao {ime}!”
Jedna od funkcija neka bude definirana lambda izrazom,
a druga standardnim načinom.
Zatim definiraj treću funkciju koja kao parametar prima
naziv funkcije za ispis dobrodošlice i poziva je tako što
pošalje vaše ime u nju.
Pozvati treću funkciju prosljeđujući joj neku od
prve dvije definirane funkcije."""


def pozdrav(ime):
    print("Pozdrav " + ime + "!")

dobrodosao = lambda ime: print("Dobrodosao " + ime + "!")

def ispisi_pozdrav(funkcija):
    funkcija("Iva")

ispisi_pozdrav(pozdrav)
ispisi_pozdrav(dobrodosao)

