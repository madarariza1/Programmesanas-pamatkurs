# Ievade
1. Programma pajautā spēlētājam viņa varoņa vārdu
2. sākotnējo HP(dzīvību)
3. Atlikušais HP

# Apstrāde
4. Spēle aprēķinās spēlētāja atlikušo HP

# Izvade
5. Spēlētājs redzēr teikumu- Tev ir palicis .... HP

mainīgā vārds | datu tips |  ko glabā

spēlētāja_vārds |  str     |   spēlētāja nosaukums
sākotnējais_hp  |  int     | sākotnējais HP daudzums
atlikušais      |  int     | izrēķinātais atlikušais HP

atlikusais_hp = sakotnejais_hp + (varona_limenis / 2) - 10

sakotnejais_hp nāk no input un atlikušais_hp tiek izrēķināts.
                                  kods
1. 10; 15 = 10                      10
2. 30; 50 = 45                      45
3. 100;1000 = 590                  590

Formulu ir vērts pārbaidīt, lai pārliecinātos vai kods strādā.