"""Funkciju iz prethodne zadaće učitati kao funkciju
modula u novi program i pozvati je nakon traženja unosa od korisnika."""


def obrnuti_string(s):
    if s == "":
        return ""
    else:
        return obrnuti_string(s[1:]) + s[0]
