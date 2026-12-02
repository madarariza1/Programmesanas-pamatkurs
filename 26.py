"""
Autors- Madara
Datums- 02.12.2016
Spēles mērķis- 
"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

#formula aprēķinās varoņa atlikuši spēku
atlikusais_hp = speks + (veiksme / 2) - 10

print(f"{vards} duelī iegūst {atlikusais_hp:.1f} punktus!")