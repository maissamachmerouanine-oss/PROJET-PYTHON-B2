MAX_POINTS = 50
force = int(input("Force (1-30) : "))
intelligence = int(input("Intelligence (1-30) : "))
agilite = int(input("Agilité (1-30) : "))

if not (1 <= force <= 30 and 1 <= intelligence <= 30 and 1 <= agilite <= 30):
    print("Erreur : Points entre 1 et 30 requis.")
    exit()

classe_choisie = input("Classe (guerrier/mage) : ").lower()
total_points = force + intelligence + agilite
is_valid = total_points <= MAX_POINTS

if classe_choisie == "guerrier":
    requirements_met = force > intelligence
elif classe_choisie == "mage":
    requirements_met = intelligence > force
else:
    print("Erreur : Classe inconnue.")
    exit()

is_character_valid = is_valid and requirements_met

print("\n--- FICHE DE PERSONNAGE ---")
print(f"Force : {force}, Intelligence : {intelligence}, Agilité : {agilite}")
print(f"Total ({total_points}/{MAX_POINTS}) : {'Valide' if is_valid else 'Invalide'}")
print(f"Prérequis : {'Valide' if requirements_met else 'Invalide'}")
print("STATUT : Création réussie !" if is_character_valid else "STATUT : Échec, corrigez les erreurs.")