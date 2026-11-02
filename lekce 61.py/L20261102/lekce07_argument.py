def scitani(a, b):
    return a + b

soucet = scitani(5, 7)
print(f"Součet 5 a 7 je {soucet}")

soucet2 = scitani(b=10, a=15)
print("Součet je:", soucet2)

def deleni(a, b):
    if b == 0:
        return "Chyba: dělení nulou není povoleno."
    else:
        return a / b
print(deleni(b=2, a=10))  # Výstup: 5.0