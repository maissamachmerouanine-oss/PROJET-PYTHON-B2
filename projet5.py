base_score = 1000 

# Saisie des performances du joueur
coins_collected = int(input("Entrez le nombre de pièces collectées : "))
no_damage_bonus = (input("Avez-vous terminé sans subir de dégâts ? (oui/non) : ").lower() == 'oui')

# Calcul du score final
coin_bonus = coins_collected * 50
final_score = (base_score + coin_bonus) * (2 if no_damage_bonus else 1)

print("\n*** NIVEAU TERMINÉ ! ***")
print(f"Score de base : {base_score}")
print(f"Bonus (pièces) : +{coin_bonus}")
print(f"SCORE FINAL : {final_score}")