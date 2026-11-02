#slovník
kontakty = {
    "jmeno": "Jan",
    "prijmeni": "Novák",
    "vek": 30,
    "mesto": "Ostrava",
    "mail": "jan.novak@email.com",
    "telefon": "123456789"
}
            # vytiskne celou datovou strukturu¨
print(f"Původní kontakty: {kontakty}")

 print(f"Jméno: {kontakty['jmeno']}")
 kontakty ["vek"] = 66
 print(f"Kontakty s novým věkem: {kontakty}")
 print (f"Nový věk: {kontakty['vek']}")
 kontakty ["mesto"] = "Ostrava"
 print(f"Kontakty s novým městem: {kontakty}")
telefon = kontakty.get("telefon")
print(f"Telefonní číslo: {telefon}")
print(f"Telefonní číslo: {kontakty['telefon']}")