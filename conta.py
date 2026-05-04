import random

class Conta:
    # Método: cria um objeto conforme a necessidade do usúario
    def __init__(self, titular, cpf, limite, chave_pix, senha):
        #Atributos:
        self.__titular = titular
        self.__cpf = cpf
        self.__agencia = 2026
        self.__conta = random.randint(100000, 999999)
        self.__saldo = 0
        self.__limite = limite
        self.__chave_pix = chave_pix
        self.__senha = senha


    def mostrar(self):
        print(f'''Titular: {self.__titular}
                \nAgência: {self.__agencia}
                \nConta: {self.__conta}''') 

    def sacar(self, valor):
        if valor <= self.__limite + self.__saldo:
            self.__saldo -= valor


        

    def extrato(self):
        print(self.__saldo)
