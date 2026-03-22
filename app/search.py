from sqlalchemy.orm import Session
from .models import Veiculo
from .schemas import FiltrosBusca

def buscar_veiculos(db: Session, filtros: FiltrosBusca):
    query = db.query(Veiculo)

    if filtros.categoria:
        query = query.filter(Veiculo.categoria.ilike(f"%{filtros.categoria}%"))

    if filtros.marca:
        query = query.filter(Veiculo.marca.ilike(f"%{filtros.marca}%"))

    if filtros.cambio:
        query = query.filter(Veiculo.cambio.ilike(f"%{filtros.cambio}%"))

    if filtros.combustivel:
        query = query.filter(Veiculo.combustivel.ilike(f"%{filtros.combustivel}%"))

    if filtros.preco_max is not None:
        query = query.filter(Veiculo.preco <= filtros.preco_max)

    if filtros.ano_max is not None:
        query = query.filter(Veiculo.ano <= filtros.ano_max)

    if filtros.ano_min is not None:
        query = query.filter(Veiculo.ano >= filtros.ano_min)

    return query.all()