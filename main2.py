
while True:
    try:
     nombre=int(input("dene moi un chifre 1 "))
     nombre2=int(input("chifre 2 "))
     print("si tu aditione")
     nombre+nombre2
     print(nombre+nombre2)
     print("si tu divise")
     nombre/nombre2
     print(nombre/nombre2)
     print("si tu multipli")
     nombre*nombre2
     print(nombre*nombre2)
     print("situ soustrai")
     nombre-nombre2
     print(nombre-nombre2)
    except ValueError:
        print("j'ai dis un nombre")
    except KeyboardInterrupt:
        print("vous avez arreter le programe")
    except KeyError:
        print("une erreur est survenu")