# Variáveis globais
saldo = 0.0  # O Saldo atual da conta
limite_saque = 500.0  #  O Limite máximo por saque
limite_saques_diarios = 3  # O número máximo de saques por dia
saques_realizados = 0  # O contador de saques efetuados
transacoes = []  # A lista de transações realizadas

# Função: Realiza um depósito
def depositar(valor):
    global saldo
    if valor > 0:
        saldo += valor
        transacoes.append(f"Depósito: R$ {valor:.2f}")
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
    else:
        print("Operação falhou: valor de depósito inválido.")

# Função: Realiza um saque
def sacar(valor):
    global saldo, saques_realizados
    if valor <= 0:
        print("Operação falhou: valor de saque inválido.")
    elif valor > saldo:
        print("Operação falhou: saldo insuficiente.")
    elif valor > limite_saque:
        print(f"Operação falhou: limite por saque é R$ {limite_saque:.2f}.")
    elif saques_realizados >= limite_saques_diarios:
        print("Operação falhou: limite diário de saques atingido.")
    else:
        saldo -= valor
        saques_realizados += 1
        transacoes.append(f"Saque: -R$ {valor:.2f}")
        print(f"Saque de R$ {valor:.2f} realizado com sucesso.")

# Função: Exibe o extrato da conta
def extrato():
    print("\n=== Extrato da Conta ===")
    if not transacoes:
        print("Nenhuma transação realizada.")
    else:
        for transacao in transacoes:
            print(transacao)
    print(f"\nSaldo atual: R$ {saldo:.2f}")
    print("========================\n")

# Execução de exemplo
if __name__ == "__main__":
    depositar(1500.45)
    sacar(15)
    extrato()
