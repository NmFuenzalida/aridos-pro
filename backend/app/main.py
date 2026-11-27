from fastapi import FastAPI

from app.core.config import settings


from app.api.operations import router as operations_router

app = FastAPI(title=settings.app_name)

app.include_router(operations_router, prefix="/api", tags=["operations"])


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
