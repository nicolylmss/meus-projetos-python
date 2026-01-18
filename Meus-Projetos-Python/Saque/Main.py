class Main:
    pass

from Saque.Cliente import Cliente

from Conta import Conta

c1= Cliente("João", "114444-8888")
conta=Conta(c1.get_nome(), 1222)

conta.deposita(100)
conta.saque(50)
conta.extrato()
