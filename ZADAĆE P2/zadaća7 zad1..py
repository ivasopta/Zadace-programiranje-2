"""Napisati rekurzivnu funkciju koja kao parametar prima string,
a kao rezultat taj string ispisuje sa zada."""

def obrnuti_string(s):
    if s == "":
        return ""
    else:
        return obrnuti_string(s[1:]) + s[0]

txt = input("Unesite string: ")
rez = obrnuti_string(txt)
print(rez)
