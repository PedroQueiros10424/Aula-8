a=int(input("Início"))
b=int(input("Fim"))
opçao=int(input("Qual opção queres?1 (numeros pares) ou 2 (numeros impares)?"))
for x in range(a, b+1):
        if opçao==1:
            if x % 2 ==0:
                print(x)
        if opçao==2:
            if x % 2 ==1:
                print(x)
        else:
            print("Opção inválida")
            break

print("FIM")
