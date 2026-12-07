
import os

print("===================================")
print("       BIENVENUE AU MINI QUIZ")
print("===================================")

environnement = os.getenv("APP_ENV", "development")
print("Environnement :", environnement)

nom = input("Entrez votre nom : ")
print("Bonjour", nom, "!")

print("\nQuestion : Quel est le rôle de Docker ?")
print("1. Gerer des conteneurs")
print("2. Modifier des images")
print("3. Creer des bases de donnees")

reponse = input("Votre réponse : ")

if reponse == "1":
    print("Bravo ! Bonne réponse.")
else:
    print("Mauvaise réponse. La bonne réponse est 1.")

print("Fin du quiz.")
