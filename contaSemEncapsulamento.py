class ContaSemEncapsulamento:
    def __init__(self, titular, saldo, senha):
        self.titular = titular
        self.saldo = saldo
        self.senha = senha
    
    def ver_saldo(self, senha_digitada):
        if senha_digitada == self.senha:
            print(f"Saldo de {self.titular}: R${self.saldo:.2f}")
        else:
            print("Senha incorreta! Acesso negado.")
        
conta1 = ContaSemEncapsulamento("Renato", 12000.00, "5943")

conta1.ver_saldo("5943")

conta1.saldo = 999_999.00
conta1.senha = "0000"
conta1.titular = "Novo Titular"

conta1.ver_saldo("0000")