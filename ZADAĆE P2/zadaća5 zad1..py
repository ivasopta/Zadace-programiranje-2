"""Napisati regex za provjeru validnosti unosa e-maila.
E-Mail mora biti formata ime.prezime@fpmoz.sum.ba
Nakon toga napisati regex za provjeru eduId koji mora
biti formata ime.prezimeX@sum.ba 
X predstavlja bilo koji broj (moze ici u beskonacnost),
a taj broj ne mora postojati (može biti samo ime.prezime@sum.ba).
Od korisnika zatražiti unos maila i eduid te ispisati uspješnost.

Istražiti greedy i non-greedy quantifiers."""

import re

result = None
regex = r"^[a-z]+\.[a-z]+@fpmoz\.sum\.ba$"

while not result:
    txt = input("Unesite e-mail (ime.prezime@fpmoz.sum.ba): ")
    result = re.search(regex, txt)

print("E-mail je ispravan:", result.group())

result2 = None
regex2 = r"^[a-z]+\.[a-z]+\d*@sum\.ba$"

while not result2:
    txt2 = input("Unesite eduId (ime.prezime@sum.ba ili ime.prezime123@sum.ba): ")
    result2 = re.search(regex2, txt2)

print("EduId je ispravan:", result2.group())

