texte_original = input("Entrez un mot ou une phrase : ")
longueur = len(texte_original)
texte_maj = texte_original.upper()
texte_min = texte_original.lower()
texte_inverse = texte_original[::-1]

print("\n--- Analyse ---")
print(f"Original : {texte_original}")
print(f"Longueur : {longueur} caractères")
print(f"Majuscules : {texte_maj}")
print(f"Minuscules : {texte_min}")
print(f"Inversé    : {texte_inverse}")
if texte_original.lower() == texte_inverse.lower():
    print(" C'est un palindrome !")
else:
    print(" Ce n'est pas un palindrome.")