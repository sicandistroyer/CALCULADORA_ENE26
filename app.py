def menu ():
    print("\n*** C A L C U L A D O R A ***")
    print("1. Suma")
    print("2. Resta")
    print("3. Division")
    print("4. Multiplicacion")
    print("5. Salir")
    op = input("Selecciona una opción -> ")
    return op

def suma(a,b):
    return a + b

def resta(a,b):
    return a - b

def division(a,b):
    try:
        resul = a / b
    except ZeroDivisionError:
        return "Error al dividir entre cero"
    
    return resul

def multiplicacion(a,b):
    return a * b

if __name__ == "__main__":
    while True:
        op = menu()

        if op in ['1','2','3','4','5']:

            if op == '5':
                print("*** B Y E *** ")
                break

            a = float(input("Ingresa el primer número -> "))
            b = float(input("Ingresa el segundo número -> "))
            
            if op == '1':
                print(f"La suma de {a} + {b} = {suma(a,b)}")
            
            if op == '2':
                print(f"La resta de {a} - {b} = {resta(a,b)}")
            
            if op == '3':
                print(f"La division de {a} / {b} = {division(a,b)}")
            
            if op == '4':
                print(f"La multiplicacion de {a} * {b} = {multiplicacion(a,b)}")
                
        else:
            print("*** Opción incorrecta, intentalo de nuevo ***")
        