
#la quantité originale de l'ingrédient
original_amount_str = input("Entrez la quantité originale de l'ingrédient (ex: 250) : ")
original_amount = float(original_amount_str)  # Conversion en float

#le nombre de personnes pour la recette originale
original_servings_str = input("Pour combien de personnes la recette originale est-elle conçue ? ")
original_servings = int(original_servings_str)  # Conversion en int

#le nombre de personnes souhaité
desired_servings_str = input("Pour combien de personnes souhaitez-vous cuisiner ? ")
desired_servings = int(desired_servings_str)  # Conversion en int

# Calculer le facteur d'ajustement
scaling_factor = desired_servings / original_servings

# Calculer la nouvelle quantité
new_amount = original_amount * scaling_factor
# Arrondir la nouvelle quantité à une décimale
new_amount = round(new_amount, 1)

print("\n--- RECETTE AJUSTÉE ---")
print(f"La recette originale est pour {original_servings} personnes.")
#la nouvelle quantité requise
print(f"Pour cuisiner pour {desired_servings} personnes, vous aurez besoin de {new_amount} unités de votre ingrédient.")