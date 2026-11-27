from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.mixins import AuditMixin


class Product(AuditMixin, Base):
    __tablename__ = "products"

    name: Mapped[str] = mapped_column(String(100), nullable=False)
    code: Mapped[str] = mapped_column(String(50), nullable=True, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    unit: Mapped[str] = mapped_column(String(20), nullable=False, default="m3")  # m3, ton
    price_per_unit: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class Client(AuditMixin, Base):
    __tablename__ = "clients"

    rut: Mapped[str] = mapped_column(String(12), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(180), nullable=False)
    address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(50), nullable=True)
    email: Mapped[str | None] = mapped_column(String(100), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class Worksite(AuditMixin, Base):
    __tablename__ = "worksites"

    client_id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), ForeignKey("clients.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    address: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    client = relationship("Client", backref="worksites")


class Truck(AuditMixin, Base):
    __tablename__ = "trucks"

    patent: Mapped[str] = mapped_column(String(10), nullable=False, unique=True, index=True)
    brand: Mapped[str | None] = mapped_column(String(50), nullable=True)
    model: Mapped[str | None] = mapped_column(String(50), nullable=True)
    year: Mapped[int | None] = mapped_column(Integer, nullable=True)
    tare_weight: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)  # kg
    max_load: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)  # kg

    # Fuel Efficiency
    expected_performance_km_l: Mapped[float] = mapped_column(Float, nullable=False, default=3.0)
    tolerance_percentage: Mapped[float] = mapped_column(Float, nullable=False, default=5.0)  # 5%

    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class Driver(AuditMixin, Base):
    __tablename__ = "drivers"

    rut: Mapped[str] = mapped_column(String(12), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(180), nullable=False)
    license_number: Mapped[str | None] = mapped_column(String(50), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(50), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class Order(AuditMixin, Base):
    __tablename__ = "orders"

    client_id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), ForeignKey("clients.id"), nullable=False)
    worksite_id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), ForeignKey("worksites.id"), nullable=False)
    product_id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), ForeignKey("products.id"), nullable=False)

    quantity_requested: Mapped[float] = mapped_column(Float, nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="pending")  # pending, in_progress, completed, cancelled

    client = relationship("Client")
    worksite = relationship("Worksite")
    product = relationship("Product")


class Dispatch(AuditMixin, Base):
    __tablename__ = "dispatches"

    order_id: Mapped[UUID | None] = mapped_column(PGUUID(as_uuid=True), ForeignKey("orders.id"), nullable=True)
    truck_id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), ForeignKey("trucks.id"), nullable=False)
    driver_id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), ForeignKey("drivers.id"), nullable=False)
    product_id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), ForeignKey("products.id"), nullable=False)

    # Weighing
    weight_in: Mapped[float] = mapped_column(Float, nullable=True)  # Entrada (Vacío o Lleno según flujo)
    weight_out: Mapped[float] = mapped_column(Float, nullable=True) # Salida
    net_load: Mapped[float] = mapped_column(Float, nullable=True)   # Calculado

    guide_number: Mapped[str | None] = mapped_column(String(50), nullable=True) # Nro Guía Despacho
    status: Mapped[str] = mapped_column(String(20), default="draft") # draft, weighed_in, completed

    # Fuel Efficiency
    distance_km: Mapped[float] = mapped_column(Float, nullable=True)
    estimated_fuel_consumption: Mapped[float] = mapped_column(Float, nullable=True) # Calculated
    real_fuel_consumption: Mapped[float] = mapped_column(Float, nullable=True) # Manual input
    fuel_alert: Mapped[bool] = mapped_column(Boolean, default=False)

    # Cycle Times Logging
    loaded_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)   # Fin de carga
    departed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True) # Salida de cantera
    arrived_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)  # Llegada a obra
    unloaded_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True) # Fin de descarga
    returned_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True) # Regreso a cantera

    observation: Mapped[str | None] = mapped_column(Text, nullable=True)

    order = relationship("Order", backref="dispatches")
    truck = relationship("Truck")
    driver = relationship("Driver")
    product = relationship("Product")


class DispatchEvent(AuditMixin, Base):
    __tablename__ = "dispatch_events"

    dispatch_id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), ForeignKey("dispatches.id", ondelete="CASCADE"), nullable=False)

    # "entered_quarry", "loading_started", "loading_completed",
    # "departed_quarry", "in_transit", "arrived_site",
    # "unloading_started", "unloading_completed", "departed_site", "returned"
    event_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)

    # Coordenadas geográficas
    latitude: Mapped[float | None] = mapped_column(Float, nullable=True)
    longitude: Mapped[float | None] = mapped_column(Float, nullable=True)

    timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False, index=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    dispatch = relationship("Dispatch", backref="events")
