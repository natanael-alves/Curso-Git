def produto (x, y):
    resultado = x * y
    return resultado

def soma (x, y):
    resultado = x + y
    return resultado
    
mutiplicacao = produto(4, 8)
sum = soma(42,4)

print(f"Resultado de 4 * 8: {mutiplicacao}")
print(f"O resultado da soma de 42 + 4: {sum}")

diferenca = sum - mutiplicacao 
print(f"Diferenca entre elas: {diferenca}")