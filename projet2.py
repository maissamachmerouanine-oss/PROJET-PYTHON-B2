# La distance totale du voyage aller-retour en kilomètres
distance_km_str = input("Entrez la distance totale du voyage aller-retour (en km) : ")
distance_km = float(distance_km_str)  # Conversion en float

# Pour 100 km, la consommation de carburant de la voiture en litres
efficiency_str = input("Entrez la consommation de carburant (litres/100 km) : ")
efficiency = float(efficiency_str)  # Conversion en float

# Le prix actuel d'un litre de carburant
prix_par_litre_str = input("Entrez le prix d'un litre de carburant (en €) : ")
prix_par_litre = float(prix_par_litre_str)  # Conversion en float

# Le nombre total de litres de carburant nécessaires
litres_necessaires = (distance_km / 100) * efficiency

# Le coût total estimé de tout le voyage
cout_total = litres_necessaires * prix_par_litre

# Le coût total arrondi à deux décimales
cout_total = round(cout_total, 2)

print("\n--- BUDGET CARBURANT ESTIMÉ ---")

# Affichage de la distance et du coût total
print(f"Distance totale du voyage : {distance_km:.2f} km")
print(f"Le coût estimé du carburant pour ce voyage sera de {cout_total:.2f} €")

# Affichage du nombre total de litres nécessaires
print(f"Nombre total de litres nécessaires : {round(litres_necessaires, 2)} litres")
