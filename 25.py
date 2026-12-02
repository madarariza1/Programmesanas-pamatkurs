# 1. Spēle pajautā spēlētājam viņa varoņa vārdu
varona_vards = input("Kāds ir tava varona vārds: ")

# 2. Sākotnējais HP un līmenis
sakotnejais_hp = 100
varona_limenis = 1000

# 3. Spēle aprēķina spēlētāja atlikušo HP
atlikusais_hp = sakotnejais_hp + (varona_limenis / 2) - 10

# 4. Spēlētājs redz rezultātu ekrānā
print(f"Sveiks, {varona_vards}! Tavs atlikušais HP ir: {atlikusais_hp}")