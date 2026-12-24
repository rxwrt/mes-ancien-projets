
try :
        print("je vais multiplier des nombre entre eux")
        valeur = int(input("donner un nombre: "))
        valeur2 = int(input("un deuxieme : "))
        valeur_final = valeur*valeur2
        print("voila ta valeur " , valeur_final)

except ValueError:
    print("entrer un nombre")