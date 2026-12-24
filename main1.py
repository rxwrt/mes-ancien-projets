
while True:
    try:
     nombres1 =int(input("donne un nombre : "))
     nombres2 =int(input("un autre : "))
     print("si tu aditione")
     nombres1+nombres2
     print(nombres1+nombres2)
     print("si tu divises")
     nombres1/nombres2
     print(nombres1/nombres2)
     print("si tu multiplies")
     nombres1*nombres2
     print(nombres1*nombres2)
     print("si tu soustrais ")
     nombres1-nombres2
     print(nombres1-nombres2)
    except ValueError:
        print("il faut un nombre")
    except KeyboardInterrupt:
        print("vous avez arreter le programe")
    except UnicodeError:
         print("une ereur c'est produite")
    except EnvironmentError:
         print("une ereur c'est produite")
    except ZeroDivisionError:
         print("une eureur c'est produite")