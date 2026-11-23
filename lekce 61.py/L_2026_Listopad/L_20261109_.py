import math

print(f"Číslo PI: {math.pi}")
print(f"Sinus 90 stupňů: {math.sin(math.pi / 2)}")   

def bezpecne_deleni(a, b):
    try:
      vysledek = a / b
    except ZeroDivisionError as zde:
        print("Chyba: Dělení nulou není povoleno.")
        return None
    except Exception as e:
        zprava = f"Nelze dělit oběkt {a} / {b}: {e}"
        print(zprava)
        return None
        raise Exception(zprava)
    finally:
      print("Dělení bylo provedeno.")   
      print ("Tento blok se provede vždy.") 
    return vysledek

print(bezpecne_deleni(10, 2))
print(bezpecne_deleni(10, 0))