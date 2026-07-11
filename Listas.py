# Lista vazia
minha_lista = []

# Lista de strings
frutas = ["maçã", "banana", "cereja"]

# Lista de números
numeros = [10, 20, 30, 40, 50]

# Lista mista (diferentes tipos de dados)
misturada = ["texto", 42, 3.14, True]


# ///

# Acessando itens específicos
primeira_fruta = frutas[0]  # Resultado: "maçã"
segunda_fruta = frutas[1]   # Resultado: "banana"

# Índices negativos acessam de trás para frente
ultima_fruta = frutas[-1]   # Resultado: "cereja"

# Fatiamento (pegando sublistas: do índice 1 até o 3, sem incluir o 4)
alguns_numeros = numeros[1:4] # Resultado: [20, 30, 40]

#

# .append() adiciona um único item ao final da lista
frutas.append("laranja")

# .insert() adiciona um item em uma posição/índice específico
frutas.insert(1, "uva") 

# .extend() junta outra lista ao final da atual
frutas.extend(["manga", "abacaxi"])

# ////

# .remove() apaga a primeira ocorrência do valor especificado
frutas.remove("banana")

# .pop() remove e guarda o último elemento (ou um índice específico)
ultimo_item = frutas.pop() 
item_zero = frutas.pop(0)

# del remove um item por índice ou apaga a lista inteira
del frutas[1]

# .clear() esvazia a lista completamente
frutas.clear()

# ///

# .remove() apaga a primeira ocorrência do valor especificado

# .pop() remove e guarda o último elemento (ou um índice específico)
frutas = ["maçã", "banana", "cereja", "melancia"]

ultimo_item = frutas.pop() 
item_zero = frutas.pop(0)

# del remove um item por índice ou apaga a lista inteira
del frutas[1]

# .clear() esvazia a lista completamente
frutas.clear()


## 

frutas = ["maçã", "banana", "cereja"]
numeros = [1, 2, 3, 4, 5]

# Exemplo 1: O 'for' básico (percorrendo item por item)
for fruta in frutas:
    print(f"Eu gosto de {fruta}")

# Exemplo 2: Usando enumerate() para obter o ÍNDICE e o VALOR juntos
# (Excelente para quando você precisa saber a posição do item)
for indice, fruta in enumerate(frutas):
    print(f"Posição {indice}: {fruta}")

# Exemplo 3: O 'while' (usando um contador para acessar os índices)
# É menos comum para listas em Python, mas importante de conhecer
contador = 0
while contador < len(frutas):
    print(f"Acessando com while: {frutas[contador]}")
    contador += 1 

# ///

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# ---------------------------------------------------------
# Cenário A: Transformando dados (sem List Comprehension)
# ---------------------------------------------------------
dobro_tradicional = []
for n in numeros:
    dobro_tradicional.append(n * 2)

# O MESMO CÓDIGO COM LIST COMPREHENSION (Transformação)
dobro_comprehension = [n * 2 for n in numeros]
# Resultado: [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]


# ---------------------------------------------------------
# Cenário B: Filtrando dados (sem List Comprehension)
# ---------------------------------------------------------
pares_tradicional = []
for n in numeros:
    if n % 2 == 0: # Se o resto da divisão por 2 for zero
        pares_tradicional.append(n)

# O MESMO CÓDIGO COM LIST COMPREHENSION (Filtragem com IF)
pares_comprehension = [n for n in numeros if n % 2 == 0]
# Resultado: [2, 4, 6, 8, 10]


# ---------------------------------------------------------
# Cenário C: Transformando E Filtrando juntos
# ---------------------------------------------------------
# Pegar os números ímpares e multiplicá-los por 10
impares_vezes_dez = [n * 10 for n in numeros if n % 2 != 0]
# Resultado: [10, 30, 50, 70, 90]

# Exemplo prático com strings: Converter todas as frutas para MAIÚSCULAS
frutas_maiusculas = [fruta.upper() for fruta in frutas]
# Resultado: ['MAÇÃ', 'BANANA', 'CEREJA']