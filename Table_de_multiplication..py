#Activite4_TAF
#un_programme_qui_permet_de_creer_un_fichier_de_table_de_multiplication

file=open("table_de_multiplication.txt","w+")
for i in range(0,11):
    file.write(f"la table de multiplication de {i}\n")
    for j in range (0,11):
     file.write(f"{i} x {j} = {i*j}\n")
file.close()
