from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ProductBase(BaseModel):
    name: str
    code: str | None = None
    description: str | None = None
    unit: str = "m3"
    price_per_unit: float = 0.0
    is_active: bool = True

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    name: str | None = None
    unit: str | None = None
    price_per_unit: float | None = None
    is_active: bool | None = None

class ProductResponse(ProductBase):
    id: UUID
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ClientBase(BaseModel):
    rut: str
    name: str
    address: str | None = None
    phone: str | None = None
    email: str | None = None
    is_active: bool = True

class ClientCreate(ClientBase):
    pass

class ClientUpdate(ClientBase):
    rut: str | None = None
    name: str | None = None
    is_active: bool | None = None

class ClientResponse(ClientBase):
    id: UUID
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class TruckBase(BaseModel):
    patent: str
    brand: str | None = None
    model: str | None = None
    year: int | None = None
    tare_weight: float = 0.0
    max_load: float = 0.0
    expected_performance_km_l: float = 3.0
    tolerance_percentage: float = 5.0
    is_active: bool = True

class TruckCreate(TruckBase):
    pass

class TruckResponse(TruckBase):
    id: UUID
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class DispatchBase(BaseModel):
    truck_id: UUID
    driver_id: UUID
    product_id: UUID
    order_id: UUID | None = None

    weight_in: float | None = None
    weight_out: float | None = None
    guide_number: str | None = None
    observation: str | None = None

    # Fuel Logic
    distance_km: float | None = None
    real_fuel_consumption: float | None = None

class DispatchCreate(DispatchBase):
    pass

class DispatchResponse(DispatchBase):
    id: UUID
    net_load: float | None = None
    estimated_fuel_consumption: float | None = None
    fuel_alert: bool
    status: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
