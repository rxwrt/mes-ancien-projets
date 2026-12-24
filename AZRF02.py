

try:
    print("bienvenue sur la calculatrice main.py la plus sofistiqué du monde !!!!!")
    nomber1 = int(input("faut se grouiller donne un nombre vite : "))
    nomber2 = int(input("faut se grouiller donne un deuxieme nombre  : "))
    print("si tu additione")
    print(nomber1+nomber2)
    print("si tu multipli")
    print(nomber1*nomber2)
    print("si tu divise")
    print(nomber1/nomber2)
    print("si tu sustrer")
    print(nomber1-nomber2)
except ValueError:
    print("imber j'ai dis un nobre")
except KeyboardInterrupt:
    print("vous aver subitmen areter le program")