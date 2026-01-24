paises = ["Brasil", "Japão", "Corea", "Autralia", "Estados Unidos"]

print("Lista original")
print(paises)

paises.append("Argentina")

print("Lista após o append")
print(paises)

paises.insert(1, "Espanha")

print("Após adicionar a Espanha")
print(paises)

paises.remove("Corea")

print("Após a remoção da Corea")
print(paises)

paises.pop(3)

print("Após a remoção por indice")
print(paises)

print("Tamanho atual da lista países")
print(len(paises))