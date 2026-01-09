
print(" Convertisseur de Températures")
print("1.Celsius vers Fahrenheit et Kelvin")
print("2.Fahrenheit vers Celsius et Kelvin")

choix = input("ton choix (1 ou 2): ")
try:
    if choix == "1":
        celsius = float(input("Entrez la température en Celsius : "))
    
        fahrenheit = (celsius * 9/5) + 32
        kelvin = celsius + 273.15
        print(f"{celsius}°C = {fahrenheit:.2f}°F = {kelvin:.2f}K")
    elif choix == "2":
        fahrenheit = float(input("Entrez la température en Fahrenheit : "))
        celsius = (fahrenheit - 32) * 5/9
        kelvin = celsius + 273.15
        print(f"{fahrenheit}°F = {celsius:.2f}°C = {kelvin:.2f}K")
    else:
        print("Choix invalide. Veuillez relancer le programme.")
except ValueError:
    print("Erreur : Veuillez entrer une valeur numérique.")