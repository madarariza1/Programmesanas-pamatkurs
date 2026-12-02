varona_vards = input("Kāds ir tava varona vārds: ")
varona_limenis = int(input("Ievadi varona līmeni: "))
sakotnejais_hp = int(input("Sākotnējais HP: "))

atlikusais_hp = sakotnejais_hp + (varona_limenis / 2) - 10

print(f"Sveiks, {varona_vards}! Tavs atlikušais HP ir: {atlikusais_hp}")