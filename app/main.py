from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import gradio as gr

from .database import SessionLocal, engine, Base
from .models import Veiculo
from .schemas import BuscaEntrada
from .ia_parser import interpretar_mensagem
from .search import buscar_veiculos

app = FastAPI(title="Agente de Busca de Carros com IA")

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def popular_banco():
    db = SessionLocal()

    if db.query(Veiculo).count() == 0:
        carros = [
            Veiculo(marca="Toyota", modelo="Corolla", ano=2020, preco=95000, categoria="Sedan", cambio="Automático", combustivel="Flex"),
            Veiculo(marca="Honda", modelo="Civic", ano=2019, preco=89000, categoria="Sedan", cambio="Automático", combustivel="Flex"),
            Veiculo(marca="Ford", modelo="EcoSport", ano=2018, preco=52000, categoria="SUV", cambio="Manual", combustivel="Flex"),
            Veiculo(marca="Renault", modelo="Duster", ano=2020, preco=58000, categoria="SUV", cambio="Manual", combustivel="Flex"),
            Veiculo(marca="Jeep", modelo="Compass", ano=2019, preco=110000, categoria="SUV", cambio="Automático", combustivel="Diesel"),
            Veiculo(marca="Fiat", modelo="Argo", ano=2021, preco=65000, categoria="Hatch", cambio="Manual", combustivel="Flex"),
            Veiculo(marca="Chevrolet", modelo="Onix", ano=2022, preco=70000, categoria="Hatch", cambio="Automático", combustivel="Flex"),
            Veiculo(marca="Toyota", modelo="Hilux", ano=2017, preco=135000, categoria="Caminhonete", cambio="Automático", combustivel="Diesel"),
        ]
        db.add_all(carros)
        db.commit()

    db.close()

popular_banco()

@app.get("/")
def home():
    return {"mensagem": "API do Agente de Busca de Carros funcionando!"}

@app.post("/buscar")
def buscar(input_data: BuscaEntrada, db: Session = Depends(get_db)):
    filtros = interpretar_mensagem(input_data.mensagem)
    resultados = buscar_veiculos(db, filtros)

    return {
        "mensagem_usuario": input_data.mensagem,
        "filtros_detectados": filtros.model_dump(),
        "quantidade_resultados": len(resultados),
        "resultados": [
            {
                "id": v.id,
                "marca": v.marca,
                "modelo": v.modelo,
                "ano": v.ano,
                "preco": v.preco,
                "categoria": v.categoria,
                "cambio": v.cambio,
                "combustivel": v.combustivel
            }
            for v in resultados
        ]
    }

def chat_busca(mensagem):
    db = SessionLocal()
    filtros = interpretar_mensagem(mensagem)
    resultados = buscar_veiculos(db, filtros)
    db.close()

    if not resultados:
        return "Não encontrei veículos com esses critérios."

    resposta = "Encontrei estes veículos:\n\n"
    for v in resultados:
        resposta += (
            f"- {v.marca} {v.modelo} | {v.ano} | "
            f"R$ {v.preco:,.2f} | {v.categoria} | "
            f"{v.cambio} | {v.combustivel}\n"
        )

    return resposta

interface = gr.Interface(
    fn=chat_busca,
    inputs=gr.Textbox(
        lines=2,
        placeholder="Ex: quero um SUV até 2020 por menos de 60 mil"
    ),
    outputs="text",
    title="Agente de Busca de Carros com IA",
    description="Digite o que você procura em linguagem natural."
)

app = gr.mount_gradio_app(app, interface, path="/gradio")