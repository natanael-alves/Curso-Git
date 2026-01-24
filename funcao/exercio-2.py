def calcular_velocidade_media(distancia, tempo):
    resultado = distancia / tempo
    resultado = round(resultado, 2)

    return resultado

dist = int(input("Informe a distancia em (Km): "))
temp = int(input("Informe o tempo (H): "))

vel_media = calcular_velocidade_media(dist, temp)

print(f"Velocidade média: {vel_media} km/h")