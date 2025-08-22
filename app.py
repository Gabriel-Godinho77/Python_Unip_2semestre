import sys
def totalGastos(aluguel, alimentacao, transporte, lazer):
    return aluguel + alimentacao + transporte + lazer

def saldoMensal(rendimentoMensal, dispesas):
    return rendimentoMensal - dispesas

def sugerirPoupanca(saldo):
    return saldo * 0.2


def main():
    try:
        rendimentoMensal = float(input("Informe o valor dos seus rendimentos mensais: R$"))
        if(rendimentoMensal < 0):
            raise ValueError("O valor de seus rendimentos mensais não pode ser negativo!")
        aluguel = float(input("Informe o valor do seu aluguel: R$"))
        if(aluguel < 0):
            raise ValueError("O valor do seu aluguel não pode ser nagativo!")
        alimentacao = float(input("Informe o valor dos seus gastos com alimentação: R$"))
        if(alimentacao < 0):
            raise ValueError("O valor da alimentação não pode ser negativo!")
        transporte = float(input("Informe o valor dos seus gastos com transporte: R$"))
        if(transporte < 0):
            raise ValueError("O Valor do transporte não pode ser negativo!")
        lazer = float(input("Informe o valor dos seus gastos com lazer: R$"))
        if(lazer < 0):
            raise ValueError("O valor do lazer não pode ser negativo!")
        gastosTotais =  totalGastos(aluguel, alimentacao, transporte, lazer)
        poupanca = input("Você possuí poupança? (S/N): ").upper()
        if( poupanca not in ["S", "N"] ):
            raise ValueError("O valor informado só pode ser S ou N!")
        possuiPoupanca = False
        if(poupanca == "S"):
            possuiPoupanca = True

        saldo = saldoMensal(rendimentoMensal, gastosTotais)

        if(saldo < 0):
            print("Cuidado, você pode estar se endividando demais!")
        elif(saldo > 0 and possuiPoupanca == True):
            print(f"Neste mês, sugiro você investir {sugerirPoupanca(saldo):.2f}")
        elif(saldo > 0 and possuiPoupanca == False):
            print("Você possui um saldo positivo ao final do mês, sugiro abrir uma poupança!")
    except ValueError as e:
        print(f"Erro na entrada dos dados: {e}")


if __name__ == "__main__":
    main()