def sacar(*valor_saque,saques_realizados,valor_limite_saque,saldo):
    if valor_saque > valor_limite_saque:
        print("Operação falhou! O valor informado é maior que o limite disponível!")
    elif saques_realizados >= 3:
        print("Operação falhou! A quantidade de saques atingiu seu limite!")
    elif valor_saque > saldo and valor_saque > 0:
        print("Operação falhou! O valor informado é maior que o saldo disponível!")
    else:
        saldo -= valor_saque
        print(
                    f"""
    OPERAÇÃO CONCLUÍDA!!!
                
Saldo atualizado: R$ {saldo:.2f}
                    """
                )
        extrato["Saídas"].append(valor_saque)
        extrato["Saldo"] = saldo
        saques += 1

def depositar(valor_deposito,saldo,/):
    if valor_deposito > 0:
        saldo += valor_deposito
        print(
            f"""
    OPERAÇÃO CONCLUÍDA!!!
                
Saldo atualizado: R$ {saldo:.2f}
                    """
        )
        extrato["Entradas"].append(valor_deposito)
        extrato["Saldo"] = saldo
    
def exibe_extrato(saldo,/,*extrato):
    texto_entradas = ""
    for valor in extrato["Entradas"]:
        texto_entradas += f"R${valor:.2f}\n"

    texto_saidas = ""
    for valor in extrato["Saídas"]:
        texto_saidas += f"R${valor:.2f}\n"

    print(
        """
====================================
EXTRATO BANCÁRIO
====================================
        """)
    print("\n[ + ] ENTRADAS: ")
    print(f"{texto_entradas if texto_entradas else "Sem movimentações"}\n")
    print("\n[ - ] SAÍDAS: ")
    print(f"{texto_saidas if texto_saidas else "Sem movimentações"}\n")
    print(f"""
====================================
SALDO ATUAL:      R$ {saldo:.2f}
====================================
            """)

def criar_usuario(lista_usuarios):
    print("Informe os dados do usuário:")
    nome = str(input("Nome: "))
    data_nascimento = input("Data de nascimento: ")
    cpf = int(input("CPF: "))
    logradouro = str(input("Logradouro: "))
    bairro = str(input("Bairro: "))
    cidade = str(input("Cidade: "))
    sigla_estado = str(input("Sigla do estado: "))
    endereco = f"{logradouro}, Bairro: {bairro}, Cidade: {cidade} - {sigla_estado}"
    
    if nome and data_nascimento and cpf and endereco:
        if cpf in [usuario["cpf"] for usuario in lista_usuarios]:
            print("CPF ja cadastrado.")
        else:
            lista_usuarios.append({"nome":nome,"data_nascimento":data_nascimento,"cpf":cpf,"endereco":endereco})
            print("Usuário cadastrado com sucesso!")

def criar_conta(lista_contas, lista_usuarios):
    print("Informe o usuário da conta:")
    cpf=int(input("CPF: "))
    usuarios_filtrados = [u for u in lista_usuarios if u["cpf"] == cpf]
    if not usuarios_filtrados:
        print("Usuário não cadastrado.")
        return
    
    usuario_encontrado = usuarios_filtrados[0]
    numero_conta = len(lista_contas) + 1
    agencia = "0001"
    usuario = usuario_encontrado["nome"]
    lista_contas.append({"agencia":agencia,"numero_conta":numero_conta,"usuario":usuario})
    print("Conta criada com sucesso!")
    return {"agencia":agencia,"numero_conta":numero_conta,"usuario":usuario}

def listar_contas(lista_contas):
    for conta in lista_contas:
        print(f"Agência: {conta['agencia']}")
        print(f"Conta: {conta['numero_conta']}")
        print(f"Usuário: {conta['usuario']}")
        print()

menu = """
=============================
  Bem-vindo ao Banco XYZ
=============================

1 - Depositar
2 - Sacar
3 - Extrato
4 - Novo usuário
5 - Nova conta
6 - Listar contas
0 - Sair
=============================
"""

saques = 0
saldo = 0
extratoCompleto = {"Entradas": [], "Saídas": [], "Saldo": saldo}
listaUsuarios = [{
    "nome":"Isaac",
    "data_nascimento":"09/01/2003",
    "cpf":"13245678910",
    "endereco":"R: N/A, Bairro: N/A, Cidade: N/A - SP"
}]
listaContas = [{
    "agencia":"0001",
    "numero_conta":1,
    "usuario":"Isaac"
}]

while True:
    input_usuario = int(input(menu))
    match input_usuario:
        case 0:
            print("Obrigado por usar o Banco XYZ. Até logo!")
            break
        case 1:
            valor_deposito = float(input("Digite o valor do depósito: R$ "))
            depositar(saldo,valor_deposito)
        case 2:
            valor_saque = float(input("Informe o valor que deseja sacar: R$ "))
            sacar(valor_saque=valor_saque, saques_realizados=saques, valor_limite_saque= 500, saldo=saldo)
        case 3:
            exibe_extrato(saldo,extrato=extratoCompleto)
        case 4:
            criar_usuario(listaUsuarios)
        case 5:
            criar_conta(listaContas,listaUsuarios)
        case 6:
            listar_contas(listaContas)
        case _:
            print("Opção inválida, selecione novamente uma operação.")
