class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
    
    def exibir(self):
        print(f'Produto: {self.nome} | Preço: R${self.preco:.2f}')

produto1 = Produto('Notebook', 3500)

produto2 = Produto('Geladeira', 5999)

produto1.exibir()
produto2.exibir()