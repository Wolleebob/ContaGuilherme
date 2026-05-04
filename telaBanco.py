from conta import Conta
contaGuilherme = Conta("Guilherme", "123.456.789-00", 500, "1234", 5678)
contaGuilherme.mostrar()
contaGuilherme.extrato()

# CRIAR OS SEGUINTES MÉTODOS:
contaGuilherme.sacar(456)
contaGuilherme.extrato()

conta2 = Conta("Fulaino", "123.456.789-00", 500, "9999", 1234)
contaGuilherme.pix(conta2, 250)