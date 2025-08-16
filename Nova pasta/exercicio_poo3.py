class ContaBancaria:

    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self,valor):
        self.saldo += valor

    def sacar(self,valor):
        self.saldo -= valor

    def exibir_saldo(self):
        print(self.saldo)

conta1 = ContaBancaria('Gabriel')

conta1.depositar(1000)
conta1.depositar(500)
conta1.exibir_saldo()
