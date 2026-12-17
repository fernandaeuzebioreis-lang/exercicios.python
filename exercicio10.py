class ContaBancaria:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0

    def depositar(self, valor):
        self.saldo = self.saldo + valor

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo = self.saldo - valor
        else:
            print("Saldo insuficiente")


conta1 = ContaBancaria("Maria")
print(conta1.titular)
print(conta1.saldo)
conta1.depositar(200)
conta1.sacar(80)
print(conta1.saldo)
conta1.sacar(500)
print(conta1.saldo)