# Simulación de cajero automático

# --- Funciones ---
def consultar(saldo):
    print(f"\n💰 Su saldo actual es: ${saldo:.2f}\n")
    return saldo

def retirar(saldo):
    monto = float(input("Ingrese el monto a retirar: "))
    if monto <= 0:
        print("⚠️ El monto debe ser mayor a 0.\n")
    elif monto > saldo:
        print("⚠️ Fondos insuficientes.\n")
    else:
        saldo -= monto
        print(f"✅ Retiro exitoso. Nuevo saldo: ${saldo:.2f}\n")
    return saldo

def depositar(saldo):
    monto = float(input("Ingrese el monto a depositar: "))
    if monto <= 0:
        print("⚠️ El depósito debe ser mayor a 0.\n")
    else:
        saldo += monto
        print(f"✅ Depósito exitoso. Nuevo saldo: ${saldo:.2f}\n")
    return saldo


# --- Programa principal ---
PIN_CORRECTO = "1234"
saldo = 1000.0
intentos = 0

# Verificación del PIN
while intentos < 3:
    pin = input("Ingrese su PIN de 4 dígitos: ")
    if pin == PIN_CORRECTO:
        print("\n✅ Acceso concedido.\n")
        break
    else:
        intentos += 1
        print("❌ PIN incorrecto.")
        if intentos == 3:
            print("🚫 Cuenta bloqueada.")
            exit()

# Menú principal
while True:
    print("------ CAJERO AUTOMÁTICO ------")
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        saldo = consultar(saldo)
    elif opcion == "2":
        saldo = retirar(saldo)
    elif opcion == "3":
        saldo = depositar(saldo)
    elif opcion == "4":
        print("👋 Gracias por usar el cajero. ¡Hasta luego!")
        break
    else:
        print("⚠️ Opción no válida.\n")
