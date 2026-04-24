def lerint(msg):
    while True:
        try:
            dado = int(input(msg))
            
            return dado
            
        except:
            print("\nERRO. 🚨❌ texto Invalido. Tente Novamente!\n")
            continue


def lerstr(msg):
    while True:
        try:
            dado = str(input(msg))
            return dado
        except:
            print("\nERRO. 🚨❌ texto Invalido. Tente Novamente!\n")
            continue