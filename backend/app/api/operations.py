from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.operations import Client, Dispatch, Product, Truck
from app.schemas.operations import (
    ClientCreate,
    ClientResponse,
    DispatchCreate,
    DispatchResponse,
    ProductCreate,
    ProductResponse,
    TruckCreate,
    TruckResponse,
)

router = APIRouter()

# --- Products ---
@router.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@router.get("/products", response_model=list[ProductResponse])
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    stmt = select(Product).offset(skip).limit(limit)
    return db.scalars(stmt).all()

# --- Clients ---
@router.post("/clients", response_model=ClientResponse)
def create_client(client: ClientCreate, db: Session = Depends(get_db)):
    db_client = Client(**client.model_dump())
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client

@router.get("/clients", response_model=list[ClientResponse])
def read_clients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    stmt = select(Client).offset(skip).limit(limit)
    return db.scalars(stmt).all()

# --- Trucks ---
@router.post("/trucks", response_model=TruckResponse)
def create_truck(truck: TruckCreate, db: Session = Depends(get_db)):
    db_truck = Truck(**truck.model_dump())
    db.add(db_truck)
    db.commit()
    db.refresh(db_truck)
    return db_truck

@router.get("/trucks", response_model=list[TruckResponse])
def read_trucks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    stmt = select(Truck).offset(skip).limit(limit)
    return db.scalars(stmt).all()

# --- Dispatches (Logic Core) ---
@router.post("/dispatches", response_model=DispatchResponse)
def create_dispatch(dispatch: DispatchCreate, db: Session = Depends(get_db)):
    # 1. Validate Truck
    truck = db.get(Truck, dispatch.truck_id)
    if not truck:
        raise HTTPException(status_code=404, detail="Truck not found")

    # 2. Logic for weighing
    weight_in = dispatch.weight_in or truck.tare_weight
    weight_out = dispatch.weight_out or 0.0
    net_load = 0.0

    # Simple logic: If both present, calculate net load
    if weight_in and weight_out:
        net_load = abs(weight_out - weight_in)

    # 3. Logic for Fuel Efficiency
    estimated_fuel = 0.0
    fuel_alert = False

    if dispatch.distance_km and truck.expected_performance_km_l > 0:
        estimated_fuel = dispatch.distance_km / truck.expected_performance_km_l

        if dispatch.real_fuel_consumption:
            desviacion = abs(dispatch.real_fuel_consumption - estimated_fuel)
            limite = estimated_fuel * (truck.tolerance_percentage / 100.0)
            if desviacion > limite:
                fuel_alert = True

    # 4. Create Dispatch
    db_dispatch = Dispatch(
        **dispatch.model_dump(),
        net_load=net_load,
        estimated_fuel_consumption=estimated_fuel,
        fuel_alert=fuel_alert,
        status="completed" if (weight_in and weight_out) else "draft"
    )

    db.add(db_dispatch)
    db.commit()
    db.refresh(db_dispatch)
    return db_dispatch

@router.get("/dispatches", response_model=list[DispatchResponse])
def read_dispatches(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    stmt = select(Dispatch).offset(skip).limit(limit)
    return db.scalars(stmt).all()
