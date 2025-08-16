class Carro:

    def __init__(self,modelo,ligado = False):
        
        self.modelo = modelo
        self.ligado = ligado

    def ligar(self):
        self.ligado = True

    def desligar(self):
        self.ligado = False

    def status(self):

        if self.ligado == True:
            print(f'Seu carro {self.modelo} está ligado')
        else:
            print(f'Seu carro {self.modelo} está desligado')

        return None

carro1 = Carro('Fox')

carro1.desligar()
carro1.ligar()

carro1.status()