#temperatura = input("Digite uma temperatura: ")
#pressao = input("Digite a pressão: ")

#if temperatura > 80:
#    print("Alerta")
#else:
#    print("Temperatura Normal")
    
    
print("====================================")
print("   SISTEMA DE MONITORAMENTO")
print("====================================")

# Entrada de dados
try:
    temperatura = float(input("Digite a temperatura (°C): "))
    pressao = float(input("Digite a pressão (bar): "))

    print("\n--- RESULTADO DA ANÁLISE ---")

    # Verificação da temperatura
    if temperatura > 80:
        print("ALERTA: Temperatura acima do limite!")
    else:
        print("Temperatura Normal")

    # Verificação da pressão
    if pressao > 10:
        print("ALERTA: Pressão acima do limite!")
    else:
        print("Pressão Normal")

    # Classificação geral do equipamento
    if temperatura > 80 or pressao > 10:
        print("\nSTATUS: EQUIPAMENTO EM ALERTA!")
    else:
        print("\nSTATUS: EQUIPAMENTO OPERANDO NORMALMENTE.")

except ValueError:
    print("ERRO: Digite apenas valores numéricos.")

print("\nMonitoramento finalizado.")

    