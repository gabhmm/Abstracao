class Fila:

    def __init__(self):

        self._items = []
        print('Fila criada')
    
    def enqueue(self,item):

        if item in self._items or item == None:
            print('Invalido! Tente novamente')
            return
        
        return self._items.append(item)

    def dequeue(self):

        if self.is_empty():

            print('A fila está vazia')
            return

        return self._items.pop(0)     

    def front(self):

        if self.is_empty():
            print('A fila está vazia')
            return

        return self._items[0]
    def is_empty(self):    

        return len(self._items) == 0