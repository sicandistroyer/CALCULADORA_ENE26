def menu ():
    print("\n*** C A L C U L A D O R A ***")
    print("1. Suma")
    print("2. Salir")
    op = input("Selecciona una opción -> ")
    return op

def suma(a,b):
    return a + b

if __name__ == "__main__":
    while True:
        op = menu()

        if op in ['1','2']:

            if op == '2':
                print("*** B Y E *** ")
                break
            
            if op == '1':
                a = float(input("Ingresa el primer número -> "))
                b = float(input("Ingresa el segundo número -> "))
                print(f"La suma de {a} + {b} = {suma(a,b)}")
        else:
            print("*** Opción incorrecta, intentalo de nuevo ***")
        


    

    #resultado = round (a + b, 2)

    #print(f"La suma de {a} + {b} = {resultado}")