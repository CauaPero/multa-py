def cadastrar_infracao():
    placa = input("Informe a placa do veículo: ")
    nome = input("Informe o nome do motorista: ")
    v = float(input("Informe a velocidade registrada (km/h): "))
    vmp = float(input("Informe a velocidade máxima permitida (km/h): "))
    reincidencia = input("O motorista já foi multado antes? (s/n): ")
    
    return placa, nome, v, vmp, reincidencia

def classificar_infracao(v, vmp):
    porcentagem_acima = (v - vmp) / vmp * 100
    if v <= vmp: 
        return "Nenhuma infração"
    elif porcentagem_acima <= 20:
        return "Infração leve"
    elif porcentagem_acima <= 50:
        return "Infração grave"
    else:
        return "Infração gravíssima"
    
def verificar_reincidencia(reincidencia, multa):
    if reincidencia == "s":
        multa *= 2  
    return multa

def verificar_curso_reciclagem(infracao):
    if infracao == "Infração gravíssima":
        print("Necessário realizar reciclagem")
        return True  
    return False 

def simular_pagamento(multa):
    pagar_imediatamente = input("Deseja pagar a multa imediatamente? (s/n): ")
    if pagar_imediatamente == 's':
        multa *= 0.80  
    return multa

def exibir_resultados(infracao, multa, pontos, curso_reciclagem):
    print(f"Classificação da Infração: {infracao}")
    print(f"Valor da multa: R$ {multa:.1f}")
    print(f"Pontos na CNH: {pontos}")
    if curso_reciclagem:
        print("O motorista deve realizar um curso de reciclagem no Detran.")

def main():

    placa, nome, v ,vmp, reincidencia = cadastrar_infracao()
    infracao = classificar_infracao(v, vmp)
    multa = 0  
    
    if infracao == "Infração leve":
        multa = 130.6
        pontos = 0
    elif infracao == "Infração grave":
        multa = 195.23
        pontos = 5
    elif infracao == "Infração gravíssima":
        multa = 880.41
        pontos = 7

    print(f"Placa do motorista ={placa}")
    print(f"Nome do motorista ={nome}")
    print(f"velocidade registrada = {v}")
    print(f"Velocidade máxima permitida = {vmp}")
    print(f"Reinicidencia = {reincidencia}")
    
    multa = verificar_reincidencia(reincidencia, multa)
    multa = simular_pagamento(multa)
    curso_reciclagem = verificar_curso_reciclagem(infracao)
    exibir_resultados(infracao, multa, pontos, curso_reciclagem)

main()

