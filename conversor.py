def celsius_para_fahrenheit(c):
    fahrenheit = (c * 9/5) + 32
    return fahrenheit




def km_para_milhas(km):
    milhas = km * 0.621371
    return milhas




def kg_para_libras(kg):
    libras = kg * 2.20462
    return libras




while True:
    print("\n===== CONVERSOR DE UNIDADES =====")
    print("1 - Celsius para Fahrenheit")
    print("2 - Quilômetros para Milhas")
    print("3 - Quilogramas para Libras")
    print("0 - Sair")


    opcao = input("\nEscolha uma opção: ")


    if opcao == "1":
        c = float(input("Digite a temperatura em Celsius: "))
        resultado = celsius_para_fahrenheit(c)
        print(f"Resultado: {resultado:.2f} Fahrenheit")


    elif opcao == "2":
        km = float(input("Digite a distância em quilômetros: "))
        resultado = km_para_milhas(km)
        print(f"Resultado: {resultado:.2f} milhas")


    elif opcao == "3":
        kg = float(input("Digite o peso em quilogramas: "))
        resultado = kg_para_libras(kg)
        print(f"Resultado: {resultado:.2f} libras")


    elif opcao == "0":
        print("Programa encerrado. Até mais!")
        break


    else:
        print("Opção inválida! Tente novamente.")