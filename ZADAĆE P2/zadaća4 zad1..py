"""Potrebno napisati regex koji vraca podudaranje
ukoliko se unese string koji počinje kao prvo
slovo vašeg imena, a završava kao pr
vo slovo prezimena. String mora sadržavati bar
jedan broj između 0 i 5 i razmak."""


import re

result = None
regex = r"^I.*[0-5].*\s.*S$"

while not result:
    txt = input("Unesite string: ")
    result = re.search(regex, txt)

print(result.group())
