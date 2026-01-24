dicionario = {
    "nome": "Natanael",
    "estado": "Manaus",
    "altura": 1.73

}

print(f"Tipo do meu dicionario{type(dicionario)}")

print("Dicionário antes da modificação")
print(dicionario)

dicionario["nome"] = "Dev Natanael"
dicionario["Linguagem"] = "Python"

print("Dicionário após a modificação")

print(dicionario)
print(dicionario["nome"])
print(dicionario["estado"])