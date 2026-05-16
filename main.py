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
# SALGADOS
# =========================

tipos_salgado = [
    "coxinha",
    "empada",
    "risoles",
    "esfirra",
    "pastelzinho"
]

recheios_salgado = [
    "frango com catupiry",
    "carne moída",
    "queijo",
    "pizza",
    "calabresa"
]

massas_salgado = [
    "massa crocante",
    "massa tradicional",
    "massa integral",
    "massa amanteigada"
]

extras = [
    "com molho especial",
    "com orégano",
    "com queijo extra",
    "apimentado",
    "assado"
]

def gerar_salgado():
    tipo = random.choice(tipos_salgado)
    recheio = random.choice(recheios_salgado)
    massa = random.choice(massas_salgado)
    extra = random.choice(extras)

    salgado = f"""
🥟 SALGADO GERADO 🥟
Tipo: {tipo}
Recheio: {recheio}
Massa: {massa}
Extra: {extra}
"""
    return salgado


# =========================
# GERAR COMBINAÇÕES
# =========================

quantidade = 1

print("\n======== SALGADOS ========")

for i in range(quantidade):
    print(gerar_salgado())

print("======== BOLOS ========")

for i in range(quantidade): 
    print(gerar_bolo())