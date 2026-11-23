import os

script_dir = os.path.dirname(os.path.abspath(__file__))
soubor_cesta = os.path.join(script_dir, "data.txt")
print("otevírám soubor v adresáři:", script_dir)

try:
    with open(soubor_cesta, "r", encoding="utf-8") as soubor:
        line = soubor.readline()
        while line:
            print(line.strip()) 
            line = soubor.readline()
        obsah = soubor.read()
        print(obsah)
except FileNotFoundError:
    print("Soubor nebyl nalezen.")
