valor = float(input("Digite o valor da compra"))
if valor > 100:
   print("Desconto de 10% ")
elif  valor > 500:
   print("Desconto de 20% ")

else:
    print("valor < 100, sem desconto!")