numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))
operador = input("Digite o operador (+,-,*,/)")

if operador == "+":
    resultado = numero1 + numero2
    print(f"A soma dos números é, {resultado}")
elif operador == "-":
    resultado = numero1 - numero2
    print(f"A diminuição dos números é, {resultado}")
elif operador == "*":
    resultado = numero1 * numero2
    print(f"A multiplicação dos números é, {resultado}")
elif operador == "/":
    resultado = numero1 / numero2
else:
    print("Não é possível dividir um número por zero")


