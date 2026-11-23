import math
#proměnné a řetězce
jméno = "Petr"
věk = 25
print(f"jmenuji se {jméno} a je mi {věk} let.")

numbers = [1, 2, 3, 4, 5]

numbers.append(5)
numbers.sort()
print(f"Seřazený seznam: {numbers}")
print(f"První prvek seznamu: {numbers[0]}")
print(f"Poslední prvek seznamu: {numbers[-1]}")
#Slovníky a množiny

student = {
    "jmeno": "Lojza",
    "vek": 20,
    "predmety": ["Matematika", "Fyzika"]
}

student["vek"] = 25
student["jméno"] = "Petr"
student["předmety"] = ["Matematika", "Fyzika", "Informatika"]
print("Student:", student)

data = [3,3,3,4,5,6,7,8,9,9,9,10]
unique_data = set(data)
print(f"Unikátní hodnoty: {unique_data}")

for i in range(1, 11):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:  # cislo delitelne 3
        print("Fizz")
    elif i % 5 == 0:  # cislo delitelne 5
        print("Buzz")
    else:
        print(i)

def vypocet_obvodu_obdelniku(delka, sirka):
    return 2 * (delka + sirka)

delka = 5
sirka = 3
print(f"Obvod obdelniku s delkou {delka} a sirkou {sirka} je: {vypocet_obvodu_obdelniku(delka, sirka)}")

def vypocet_obvodu_telesa(delka, sirka=None, vyska=None):
    if sirka is None and vyska is None:
        return 2 * (delka ** 2)
    elif vyska is None:
        return 2 * (delka * sirka + delka * sirka + sirka * sirka)
    else:
        return 2 * (delka * sirka + delka * vyska + sirka * vyska)
print(f"Obvod krychle s delkou {delka} je: {vypocet_obvodu_telesa(delka)}")

#odmocnina
odmocnina = math.sqrt(256)
print(f"Odmocnina z 256 je: {odmocnina}")
print(dir(math))