mot_de_passe = input("Entrez un mot de passe : ")
longueur_mot_de_passe = len(mot_de_passe)
contient_chiffre = any(char.isdigit() for char in mot_de_passe)

est_assez_long = longueur_mot_de_passe >= 8
est_fort = est_assez_long and contient_chiffre

print("\n--- RAPPORT DE FORCE DU MOT DE PASSE ---")
print(f"Longueur d'au moins 8 caractères : {'Oui' if est_assez_long else 'Non'}")
print(f"Présence d'au moins un chiffre : {'Oui' if contient_chiffre else 'Non'}")

if est_fort:
    print("Conclusion : Votre mot de passe est considéré comme fort !")
else:
    print("Conclusion : Votre mot de passe peut être amélioré.")