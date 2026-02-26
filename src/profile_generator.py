"""
Generate synthetic financial profiles matching the Credit Score API schema.

Produces randomized ClienteInput-compatible dictionaries with realistic
value distributions for Brazilian financial profiles.
"""

import random
import string
import re

from faker import Faker

fake = Faker("pt_BR")

HISTORICO_OPTIONS = ["em_dia", "atraso_leve", "atraso_grave", "inadimplente"]
HISTORICO_WEIGHTS = [0.50, 0.25, 0.15, 0.10]  

def clean_name(name: str) -> str:
    return re.sub(r"^(Sr\.|Sra\.|Srta\.|Dr\.|Dra\.)\s*", "", name).strip()

def generate_name() -> str:
    return clean_name(fake.name())


def generate_profile() -> dict:
    renda = round(random.uniform(1200, 30000), 2)

    max_divida = renda * random.uniform(0.5, 15)
    dividas = round(random.uniform(0, max_divida), 2)

    historico = random.choices(HISTORICO_OPTIONS, weights=HISTORICO_WEIGHTS, k=1)[0]

    return {
        "nome": generate_name(),
        "idade": random.randint(18, 75),
        "renda_mensal": renda,
        "dividas_totais": dividas,
        "historico_pagamentos": historico,
        "tempo_primeiro_credito_meses": random.randint(0, 360),
        "consultas_ultimos_6_meses": random.randint(0, 15),
        "quantidade_contas_bancarias": random.randint(0, 10),
    }
