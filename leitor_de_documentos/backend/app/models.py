from sqlalchemy import Column, Integer, String, Date, DateTime
from .database import Base
from datetime import datetime
import pytz

def horario_brasilia():
    return datetime.now(pytz.timezone("America/Sao_Paulo")).replace(tzinfo=None)

class Cupom(Base):
    __tablename__ = "cupons"

    id = Column(Integer, primary_key=True, index=True)
    valor_total = Column(String)
    data_emissao = Column(Date)
    cnpj = Column(String)
    data_envio = Column(DateTime, default=horario_brasilia)
