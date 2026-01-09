
print("Mini-Calculatrice:")
try:
    nombre1 = float(input("Entrez le premier nombre : "))
    nombre2 = float(input("Entrez le deuxième nombre : "))   
    operateur = input("Choisissez l'opération (+, -, *, /) : ")
    resultat = 0
    erreur = False 
    if operateur == "+":
        resultat = nombre1 + nombre2
    elif operateur == "-":
        resultat = nombre1 - nombre2
    elif operateur == "*":
        resultat = nombre1 * nombre2
    elif operateur == "/":
        if nombre2 == 0:
            print("Erreur : Division par zéro impossible !")
            erreur = True
        else:
            resultat = nombre1 / nombre2
    else:
        print("Erreur : Opérateur inconnu.")
        erreur = True
    if not erreur:
        print(f"Résultat : {nombre1} {operateur} {nombre2} = {resultat}")
except ValueError:
    print("Erreur : Vous devez entrer des nombres valides (ex: 4.5, 10).")