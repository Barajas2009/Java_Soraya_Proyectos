

def imprimirSaldo(saldo):
    print(f"Tu saldo es de: {saldo}")

def depositar(saldo, deposito):
    print(f"La cantidad del deposito es de:{saldo} ")
    saldo = saldo + int(deposito)
    imprimirSaldo(saldo) 
    return (saldo)

def retirar(saldo, monto):
    monto = int(monto)
    print(f"El monto a retirar es de: {monto} ")
    if monto > saldo:
        print(f"Fondos insuficientes")
        return (saldo)
    saldo = saldo - monto
    imprimirSaldo(saldo)
    return (saldo)

def imprimirMenu():
    print(f"Menu de Opciones:\n ")
    print(f"1-. Consultar Saldo")
    print(f"2-. Depositar")
    print(f"3-. Retirar")
    print(f"4-. Cerrar Sesion")

def cajero():
    saldo = 1000
    while True:
        imprimirMenu()
        opcion = input(f"Elije una opcion: ")
        if opcion == "1":
            imprimirSaldo(saldo)
        elif opcion == "2":
            deposito = input(f"Agregue el monto a depositar: ")
            saldo = depositar(saldo, deposito)
        elif opcion == "3":
            monto = input(f"Cuanto desea retirar: ")
            saldo = retirar(saldo, monto)
        elif opcion == "4":
            break
        else:
            print(f"Opcion Invalida")

cajero()
        

