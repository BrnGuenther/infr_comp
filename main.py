import random

# Ingredientes possíveis
massas = [
    "chocolate",
    "baunilha",
    "cenoura",
    "red velvet",
    "laranja"
]

recheios = [
    "brigadeiro",
    "doce de leite",
    "morango",
    "creme de baunilha",
    "coco"
]

coberturas = [
    "ganache",
    "chantilly",
    "cream cheese",
    "calda de chocolate",
    "caramelo"
]

decoracoes = [
    "granulado",
    "frutas vermelhas",
    "raspas de chocolate",
    "confetes",
    "castanhas"
]

def gerar_bolo():
    massa = random.choice(massas)
    recheio = random.choice(recheios)
    cobertura = random.choice(coberturas)
    decoracao = random.choice(decoracoes)

    bolo = f"""
🎂 BOLO GERADO 🎂
Massa: {massa}
Recheio: {recheio}
Cobertura: {cobertura}
Decoração: {decoracao}
"""
    return bolo

# Gerar várias combinações
quantidade = 5

for i in range(quantidade):
    print(gerar_bolo())