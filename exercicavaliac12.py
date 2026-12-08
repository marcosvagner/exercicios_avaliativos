 Valor total de uma compra:
ítens = []
print(f"Calculadora")
while True:
 nome = str(input(nome do produto))
 if nome.lower()=='fim':
  break
 try:
  quantidade = int(input("Quantidade"))
  preço = float(input("Preço unitário {R$}"))

 if preço < 0 or quantidade <= 0:
   print("Informe um preço maior do que zero e quantidade maior que zero")
   continue
else:
 print("Entrada inválida. Digite números válidos para quantidade e preço")
 continue



  
                                        
                                        
