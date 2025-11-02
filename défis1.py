prix_de_base = float(input("Entrez le prix de base : "))  
if prix_de_base <= 0:
    print("Erreur : Le prix doit être supérieur à 0.")  
    exit()  # Arrête le script si le prix est invalide
stock_count = int(input("Entrez le nombre d'articles restants : "))  
est_membre = input("Êtes-vous membre ? (oui/non) : ").lower() in ['oui', 'yes', 'o']  

est_stock_faible = stock_count < 20  
remise_membre = prix_de_base * 0.15 if est_membre else 0  # Calcule la remise pour membres (15%) si applicable
remise_vente_flash = prix_de_base * 0.10 if not est_stock_faible else 0  # Remise de 10% si le stock n'est pas faible
prix_potentiel = prix_de_base - remise_membre - remise_vente_flash  
prix_final = max(prix_potentiel, 5.00)  # le prix final n'est pas inférieur à 5,00 €

print("\n--- RÉCAPITULATIF DU PRIX ---")
print(f"Prix de base : {prix_de_base:.2f} €")  
print(f"Remise Membre : -{remise_membre:.2f} €" if remise_membre > 0 else "Remise Membre : Non applicable")  
print(f"Remise Vente Flash : -{remise_vente_flash:.2f} €" if remise_vente_flash > 0 else "Remise Vente Flash : Non applicable")  
print(f"PRIX FINAL À PAYER : {prix_final:.2f} €")  