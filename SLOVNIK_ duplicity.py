cislo_list = [1,2,2,2,3,3,3,3,4,4,5,6,7,7,7,7,7]
Unikatní_čísla = set(cislo_list)
print(f"Unikátní čísla: {Unikatní_čísla}")
print(f"Původní seznam: {cislo_list}")
prazdna_mnozina = set()
prazdna_mnozina.add(150)
prazdna_mnozina.add(90)
print(f"Množina po přidání prvků: {prazdna_mnozina}")

if 3 in Unikatní_čísla:
    print("Číslo 3 je v množině Unikatních_čísel.")
else:
    print("Číslo 3 není v množině Unikatních_čísel.")