import random

# =========================
# BOLOS
# =========================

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

# =========================
# CAFÉS
# =========================

tipos_cafe = [
    "espresso",
    "capuccino",
    "latte",
    "mocha",
    "café gelado"
]

sabores_cafe = [
    "baunilha",
    "caramelo",
    "avelã",
    "chocolate",
    "tradicional"
]

tamanhos = [
    "pequeno",
    "médio",
    "grande"
]

extras = [
    "com chantilly",
    "sem açúcar",
    "com canela",
    "com leite vegetal",
    "extra forte"
]

# =========================
# FUNÇÃO BOLO
# =========================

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

# =========================
# FUNÇÃO CAFÉ
# =========================

def gerar_cafe():
    tipo = random.choice(tipos_cafe)
    sabor = random.choice(sabores_cafe)
    tamanho = random.choice(tamanhos)
    extra = random.choice(extras)

    cafe = f"""
☕ CAFÉ GERADO ☕
Tipo: {tipo}
Sabor: {sabor}
Tamanho: {tamanho}
Extra: {extra}
"""
    return cafe

# =========================
# GERAR COMBINAÇÕES
# =========================

quantidade = 1

print("======== BOLOS ========")

for i in range(quantidade):
    print(gerar_bolo())

print("\n======== CAFÉS ========")

for i in range(quantidade):
    print(gerar_cafe())