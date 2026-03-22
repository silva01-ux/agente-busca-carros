import re
from .schemas import FiltrosBusca

def interpretar_mensagem(mensagem: str) -> FiltrosBusca:
    texto = mensagem.lower()
    filtros = FiltrosBusca()

    # categoria
    if "suv" in texto:
        filtros.categoria = "SUV"
    elif "sedan" in texto:
        filtros.categoria = "Sedan"
    elif "hatch" in texto:
        filtros.categoria = "Hatch"
    elif "caminhonete" in texto:
        filtros.categoria = "Caminhonete"

    # câmbio
    if "automático" in texto or "automatico" in texto:
        filtros.cambio = "Automático"
    elif "manual" in texto:
        filtros.cambio = "Manual"

    # combustível
    if "diesel" in texto:
        filtros.combustivel = "Diesel"
    elif "flex" in texto:
        filtros.combustivel = "Flex"
    elif "gasolina" in texto:
        filtros.combustivel = "Gasolina"
    elif "elétrico" in texto or "eletrico" in texto:
        filtros.combustivel = "Elétrico"

    # marcas
    marcas = [
        "toyota", "honda", "ford", "chevrolet", "fiat",
        "hyundai", "volkswagen", "renault", "nissan", "jeep"
    ]
    for marca in marcas:
        if marca in texto:
            filtros.marca = marca.capitalize()
            break

    # preço máximo, tipo "50 mil"
    preco_match = re.search(r"(\d+[.,]?\d*)\s*mil", texto)
    if preco_match:
        valor = float(preco_match.group(1).replace(",", "."))
        filtros.preco_max = valor * 1000
    else:
        preco_num = re.search(r"menos de\s*(\d+)", texto)
        if preco_num:
            filtros.preco_max = float(preco_num.group(1))

    # ano máximo, tipo "até 2020"
    ano_ate = re.search(r"até\s*(20\d{2})", texto)
    if ano_ate:
        filtros.ano_max = int(ano_ate.group(1))

    # ano mínimo, tipo "2019 ou mais novo"
    ano_min = re.search(r"(20\d{2}) ou mais novo", texto)
    if ano_min:
        filtros.ano_min = int(ano_min.group(1))

    return filtros