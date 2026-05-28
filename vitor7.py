# TRABALHO DE ALGORITMOS PT 3 FILIPE ROBSON, DAVID DANIEL, GABRIEL OTERO, GUILHERME ALVES, HENRIQUE FERNANDES E RAFAEL RIZZO !!!

print("Seja bem vindo! Aqui organizamos sua vida financeira")
salario = float(input("Digite seu salário: "))

while True: # coloquei o while true para toda vez q terminar no campo desejado, voltar para a a tela inicial (loop)
    tipo = int(input("\nAgora digite o número condizente com o que procura:\n 1- Calcular imposto\n 2- Calcular juros composto em compras\n 3- Metas\n 4- Calcular IPVA\n 5- Calcular IPTU\n 0- Sair\n"))
    match tipo:
        case 1:
            porcentagem_imposto = float(input(f"Qual é a porcentagem do imposto cobrado no seu salário ({salario})? "))
            valor_imposto = salario * 0.01 * porcentagem_imposto
            salario_restante = salario - valor_imposto
            print(f"O valor do imposto é: R${valor_imposto}\nO restante do salário é: R${salario_restante}")

        case 2:
            print("Vamos calcular o montante final do seu capital e o juros gerado!")
            capital = float(input("Digite seu capital inicial: "))
            taxa_de_jurosp = int(input("Digite a sua taxa de juros em porcentagem: "))
            tempo = int(input("Digite o tempo em meses que gostaria de calcular os juros: "))
            taxa_de_jurosd = taxa_de_jurosp * 0.01 
            montante = capital * (1 + taxa_de_jurosd) ** tempo # peguei a formula da internet para calcular o juros em cima de algo  
            juros_gerado = montante - capital
            print(f"O montante final de R${capital}, com juros de {taxa_de_jurosp}% ao mês por {tempo} meses, é igual a R${montante} e os juros gerados foram de R${juros_gerado}!")

        case 3:
            print(f"\nSeu salário é de R${salario}. Vamos planejar suas metas!")
            total_metas = 0
            metas = [] # para deixar em formato de lista 
            numero_meta = 1

            while True: # coloquei novamente o while true para repetir a pergunta das metas  e depois quebrar o loop caso seja digitado 'sair'
                nome_meta = str(input(f"\nMeta {numero_meta} (ou 'sair' para finalizar): "))
                if nome_meta == "sair":
                    break
                valor_meta = float(input(f"Qual o preço da meta '{nome_meta}'? R$ "))
                metas.append((nome_meta, valor_meta)) # adicionar as novas metas e novos valores à tupla
                total_metas = total_metas + valor_meta
                numero_meta = numero_meta + 1

            print("\nResumo das suas metas: ")
            for nome, valor in metas: # ordenar a lista em nome das metas e valores, para printar certo
                print(f" - {nome}: R${valor}")

            print(f"\nTotal das metas: R${total_metas}")
            saldo_restante = salario - total_metas

            if saldo_restante >= 0:
                print(f"Salário restante após metas: R${saldo_restante}")
            else:
                print(f"Suas metas ultrapassam seu salário em R${abs(saldo_restante)}") # deixar o valor positivo do valor ultrapassado

        case 4:
            # IPVA é calculado sobre o valor do veiculo, a aliquota varia por estado
            # coloquei as aliquotas mais comuns dos estados brasileiros
            print("\nVamos calcular o IPVA do seu veículo!")
            valor_veiculo = float(input("Digite o valor do seu veículo: R$ "))
            print("\nQual é o tipo do veículo?")
            print(" 1- Carro")
            print(" 2- Moto")
            tipo_veiculo = int(input("Digite o número: "))

            print("\nQual é o seu estado?")
            print(" 1- São Paulo (SP) - 4% carros / 2% motos")
            print(" 2- Rio de Janeiro (RJ) - 4% carros / 2% motos")
            print(" 3- Minas Gerais (MG) - 4% carros / 2% motos")
            print(" 4- Outro estado (vou usar 3% como média)")
            estado = int(input("Digite o número: "))

            # defini as aliquotas dependendo do estado e tipo de veiculo
            if estado == 1 or estado == 2 or estado == 3:
                if tipo_veiculo == 1:
                    aliquota = 4.0
                else:
                    aliquota = 2.0
            else:
                aliquota = 3.0

            valor_ipva = valor_veiculo * aliquota * 0.01

            print(f"\nValor do veículo: R${valor_veiculo}")
            print(f"Alíquota aplicada: {aliquota}%")
            print(f"Valor total do IPVA: R${valor_ipva:.2f}")

        case 5:
            # IPTU é calculado sobre o valor venal do imovel, a aliquota varia por cidade
            print("\nVamos calcular o IPTU do seu imóvel!")
            valor_imovel = float(input("Digite o valor venal do imóvel (valor que a prefeitura define): R$ "))
            print("\nQual é o tipo do imóvel?")
            print(" 1- Residencial")
            print(" 2- Comercial")
            tipo_imovel = int(input("Digite o número: "))

            # aliquotas variam bastante por cidade, coloquei valores medios
            if tipo_imovel == 1:
                aliquota_iptu = 1.0 # residencial costuma ter aliquota menor
            else:
                aliquota_iptu = 1.5 # comercial costuma ser um pouco maior

            valor_iptu = valor_imovel * aliquota_iptu * 0.01

            print(f"\nValor venal do imóvel: R${valor_imovel}")
            print(f"Alíquota aplicada: {aliquota_iptu}%")
            print(f"Valor total do IPTU: R${valor_iptu:.2f}")
            print("(lembrando que pagar à vista normalmente tem desconto!)")

        case 0:
            print("Encerrando, obrigado e até logo!")
            break
        case _:
            print("Opção não encontrada, tente novamente!")
