from fila import Fila

class Hospital:

    def __init__(self):
        self.fila_prioridade = fila_prioridade = Fila()
        self.fila_normal = fila_normal = Fila()

    def cadastrar_paciente(self,paciente_nome,tipo_proiridade = 0):

        if tipo_proiridade != 0 and tipo_proiridade != 1:
            raise ValueError('Tipo de prioridade invalido')
        
        if tipo_proiridade == 0:
            self.fila_prioridade.enqueue(paciente_nome)
            return
        
        self.fila_prioridade.enqueue(paciente_nome)

    def atender(self):
        
        if self.fila_normal.is_empty() and self.fila_prioridade.is_empty:
            raise IndexError('Fila vazia')

        if self.fila_prioridade.is_empty():
            return self.fila_normal.dequeue()
        
        return self.fila_prioridade.dequeue()
    
    def exibir_ordem_atendimento(self):

        lista_geral = []
        
        for paciente in self.fila_de_prioridade.get_items():
            lista_geral.append(paciente)
        
        for paciente in self.fila_normal.get_items():
            lista_geral.append(paciente)
        
        for paciente in lista_geral:
            print(paciente)


    def exibir_quantidade_em_fila(self):
        print(f"Quantidade de pacientes na fila de prioridade: {self.fila_prioridade.size()}")
        print(f"Quantidade de pacientes na fila normal: {self.fila_normal.size()}")