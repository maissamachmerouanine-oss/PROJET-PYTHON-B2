# Demande le montant total de la facture à l'utilisateur
montant_facture_str = input("Entrez le montant total de la facture : ")
montant_facture = float(montant_facture_str)  # Convertit la chaîne en un nombre flottant

# Demande le pourcentage de pourboire
pourcentage_pourboire_str = input("Entrez le pourcentage de pourboire (ex: 15, 18, 20) : ")
pourcentage_pourboire = int(pourcentage_pourboire_str)  # Convertit la chaîne en un entier

# Demande le nombre de personnes partageant la note
nombre_personnes_str = input("Entrez le nombre de personnes partageant la note : ")
nombre_personnes = int(nombre_personnes_str)  # Convertit la chaîne en un entier

# Calcule le montant du pourboire
montant_pourboire = montant_facture * (pourcentage_pourboire / 100)

# Calcule le total avec le pourboire inclus
total_avec_pourboire = montant_facture + montant_pourboire

# Calcule le montant de chaque personne
montant_par_personne = total_avec_pourboire / nombre_personnes

# Montant final par personne arrondi à deux décimales
montant_final_par_personne = round(montant_par_personne, 2)

# Affiche du paiement 
print("\n--- RÉSUMÉ DU PAIEMENT ---")
print(f"Montant total final (avec pourboire) : {total_avec_pourboire:.2f} €")
print(f"Chaque personne doit payer : {montant_final_par_personne:.2f} €")
print(f"Basé sur une facture de {montant_facture:.2f} € avec un pourboire de {pourcentage_pourboire}% partagé entre {nombre_personnes} personnes.")