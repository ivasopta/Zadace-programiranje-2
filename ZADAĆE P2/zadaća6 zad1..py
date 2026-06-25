"""Napraviti generator funkcije za ispis svih
parnih i svih neparnih brojeva manjih od prosljeđenog parametra."""

def parni(n):
    for broj in range(2, n, 2):
        yield broj

def neparni(n):
    for broj in range(1, n, 2):
        yield broj

n = int(input("Unesite broj: "))

print("Parni brojevi:")
for broj in parni(n):
    print(broj)

print("Neparni brojevi:")
for broj in neparni(n):
    print(broj)
