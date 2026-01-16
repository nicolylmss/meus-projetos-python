class Cliente:
    def __init__(self,n,fone):
        self._nome = n
        self._telefone = fone

    def get_nome(self):
        return self._nome

    def set_nome (self,n):
        self._nome = n
   