from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.mixins import AuditMixin


class Empresa(AuditMixin, Base):
    __tablename__ = "empresas"

    razon_social: Mapped[str] = mapped_column(String(180), nullable=False)
    rut: Mapped[str] = mapped_column(String(12), nullable=False)
    estado: Mapped[str] = mapped_column(String(20), nullable=False, default="activa")
    plan: Mapped[str] = mapped_column(String(30), nullable=False, default="mvp")
    timezone: Mapped[str] = mapped_column(String(50), nullable=False, default="America/Santiago")
