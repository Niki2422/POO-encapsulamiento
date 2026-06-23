class CuentaBancaria():
    def __init__(self, titular, saldo_inicial):
        self.__titular = titular #usando 2 guiones hacemos privado al atributo
        self.__saldo = saldo_inicial

# Setter (Editor, Configurador)

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"deposito de ${cantidad} exitoso")
        else:
            print("Error: no se puede depositar un saldo negativo")

    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Se retiro ${cantidad} correctamente")
        else:
            print("Fondos insuficientes o cantidad invalida")

#Getter (obtener informacion privada a traves de un metodo publico)

    def obtener_saldo(self):
        return f"El saldo actual de la cuenta es de ${self.__saldo}"
