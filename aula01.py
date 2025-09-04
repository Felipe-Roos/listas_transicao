comprimento = float(input("digite o comprimento "))
largura = float(input("Digite a largura "))
valorTela = float(input("Digite o valor da tela orçada "))

tamanhoCotorno = 2*(largura + comprimento)
valorCusto = (tamanhoCotorno*valorTela)

print(valorCusto)
