from clases.cuenta_bancaria import CuentaBancaria

#creamos instancia
cuenta = CuentaBancaria("Pepe Flores", 1000)

#obtener saldo inicial
print(cuenta.obtener_saldo())

#se agrega 500 al saldo y se obtiene el saldo
cuenta.depositar(500)
print(cuenta.obtener_saldo())

#se retira 200 y se obtiene saldo
cuenta.retirar(200)
print(cuenta.obtener_saldo())