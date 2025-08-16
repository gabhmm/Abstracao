class Fila:

    def __init__(self):
        self._items = []

    def enqueue(self,item): #enfileirar
        if item is None:
            raise ValueError('Item não pode ser nulo')
        
        if item in self._items:
            ValueError('Este item já está na fila')
        
        self._items.insert(0,item)

    def dequeue(self): #desenfileirar
        if self.is_empty():
            raise ValueError('Fila está vazia')
        
        return self._items.pop()

    def front(self): #primeiro valor

        if self.is_empty():
            raise IndexError('A fila está vaiza')
        
        return self._items[-1]

    def is_empty(self):

        return len(self._items) == 0
    
    def __str__(self):
        return str(self._items)

    def size(self):
        return len(self._items)


if __name__ == '__main__':

    try:
        fila = Fila()
        fila.enqueue('Gabriel')
        fila.enqueue('Gus')
        fila.enqueue('ahah')
        fila.dequeue()
        fila.dequeue()
        fila.dequeue()
        fila.dequeue()      
        print(fila)

    except Exception as e:
        print(e)    

    finally:
        print('Fim do programa')