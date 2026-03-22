from pydantic import BaseModel
from typing import Optional

class BuscaEntrada(BaseModel):
    mensagem: str

class FiltrosBusca(BaseModel):
    categoria: Optional[str] = None
    marca: Optional[str] = None
    cambio: Optional[str] = None
    combustivel: Optional[str] = None
    preco_max: Optional[float] = None
    ano_max: Optional[int] = None
    ano_min: Optional[int] = None